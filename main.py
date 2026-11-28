import hashlib  # used for sha-256 hashing to create an understandable ID string
from scapy.all import sniff, Dot11, RadioTap, Dot11Elt
import os  # check if program is running as root
import subprocess  # for running bash commands
import threading
import time
import numpy as np #used for LDPL
# some imports like time may be used outside of just this, watch out for those

foundclusters = {}  # used to contain sets of fingerprints per each new cluster
clusterRSSIs = {}  # used to contain lists of rssis per each new cluster
finalclusters = {}  # used to contain lists with final rssis and other relevant values

# threading definitions
interface = wlan1mon
channels = [1, 6, 11]  # theres technically 13 channels but these will pick up macs easy
hopinterval = 0.5  # seconds sniffing per channel, may need to mess around for max optimization
stophopping = threading.Event()  # threading safe boolean for starting and stopping hopping daemon


# kalman definitions
processvariance = 0.25 #assume target is at walking speed
measurementvariance =  #tbd

# log distance path loss definitions
refdist = 1 #d0, assume 2.4GHz
RSSIref = #tbd
pathlossexp = input(“surroundings: “) #placeholder, configure to slider in gui later
humanoffset = 5.0 #offset added to adjust for human body interference

# define kalman filter and log distance path loss here (in that order)
def kalmanfilter1D(currentRSSIset, initialestimate, initialerror, processvariance, measurementvariance):
    currentestimate = initialestimate
    currenterror = initialerror

    for i in currentRSSIset:
        predictedestimate = currentestimate
        predictederror = currenterror + processvariance

        kalmangain = predictederror / (predictederror * measurementvariance)
        currentestimate = predictedestimate + kalmangain * (i - predictedestimate)
        currenterror = (1 - kalmangain) * predictederror

    return currentestimate  # maybe round later on just to be safe



def channelhop(iface, channels, hopinterval):  # daemon to hop channels
    while not stophopping.is_set():
        for ch in channels:  # i variable already used later, ch represents channel
            if stophopping.is_set:
                break
            try:  # risky, these are bash commands that could hang
                subprocess.run(
                    ["iw", "dev", iface, "set", "channel", str(ch)],
                stdout = subprocess.DEVNULL,
                stderr = subprocess.DEVNULL,  # run silently, throw output into null
                check = False  # if command fails, python wont raise exception
                )
            except: Exception  # discards any other errors and moves on, could print as var for debug if anything
            time.sleep(hopinterval)

    def GetToeprint(pkt):  # fingerprinting source devices
        IEsequence = []
        IEPayloadBuffer = b""  # encode for hashlib digestibility

        elt = pkt.getlayer(Dot11Elt)  # fetches information elements from 802.11 layer
        while elt:  # keeps looping till all IEs have been cycled through
            IEsequence.append(str(elt.ID))
            if elt.ID in [45, 127, 191]:  # 221 also effective but apple scrambles
                IEPayloadBuffer += elt.info
            elt = elt.payload.getlayer(Dot11Elt)

        if not IEsequence:
            return None

        fprintstring = ", ".join(IEsequence).encode("utf - 8")+IEPayloadBuffer  # join and encode
        return hashlib.sha256(fprintstring).hexdigest()[:16]  # hash, hex, and split off first 16

    def sniff_my_toes(pkt):
        if pkt.haslayer(Dot11) and pkt.haslayer(RadioTap):

            if pkt.haslayer(RadioTap) and hasattr(pkt[radiotap], "dBm_AntSignal"):
                rssi = pkt[RadioTap].dBm_AntSignal  # this is our rssi, surprisingly easy

            if pkt.type == 0 and pkt.subtype == 4:  # checks for probe req management frame

                sourcemac = pkt[Dot11].addr2

                try:  # trying because might be risky
                    firstbit = int(sourcemac.split ":", 16)  # isolate first byte from mac
                    randomized = bool(firstbyte & 0b00000010)  # check if second-LSB is LAA
                except (ValueError, AttributeError):
                    return

                print("incoming mac: ", sourcemac)
                captured_requests.append(sourcemac)

                toeprint = GetToeprint

                if toeprint:
                    if toeprint not in foundclusters:
                        foundclusters[toeprint] = set()  # creates a set for the new cluster
                        clusterRSSIs[toeprint] = []  # creates a list to contain rssis of cluster

                    foundclusters[toeprint].add(sourcemac)
                    clusterRSSIs[toeprint].append(rssi)

                    currentRSSIset = clusterRSSIs.get(toeprint)

                    if len(currentRSSIset) > 2:  # checks if should mean or not
                        initialestimate = sum(currentRSSIset[:3]) / len(currentRSSIset[:3])
                        RSSIaveraged = True
                    else:
                        initialestimate = currentRSSIset[0]
                        RSSIaveraged = False

                    if RSSIaveraged = True:
                        initialerror = measurementvariance / 3  # rssi window (N)
                    else:
                        initialerror = measurementvariance

                    filteredRSSI = kalmanfilter1D(currentRSSIset, initialestimate, initialerror, processvariance, measurementvariance)
                    filteredRSSI = round(filteredRSSI, 2)

                    finalRSSI = LogDistPathLoss(filteredRSSI)  # convert rssi to meters
                    finalclusters[toeprint] = [finalRSSI]
                # no need to check if key exists as value is always overwritten

    if __name__ == "__main__":  # if program is main
        if os.geteuid() != 0:  # check if running as root
            exit("you forgot to run as sudo smh")

        hopthread = threading.Thread(target=channelhop, args=(interface, channels, hopinterval), daemon=True)
        hopthread.start()

        #possibly add an if statement here for user interaction in terms of starting sniff
        try:  # so finally can be used
            sniff(iface= "wlan1mon", prn=sniff_my_toes, store = 0)
            # iface defines the interface, im assuming wlan1mon will be the dongle
            # this should go in the main loop
        finally:
            stophopping.set()
            hopthread.join()

#Use final