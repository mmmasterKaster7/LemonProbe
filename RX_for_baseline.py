from scapy.all import AsyncSniffer, RadioTap, Dot11
from scipy.stats import median_abs_deviation, iqr
import numpy as np

samplemac = "02:11:22:33:44:55” #mac address of the cardputer zero sending the packet"
capturedprobeRSSIs = [] #hold all of the RSSIs to process
packetcount = 0

def getkalmanR(capturedprobeRSSIs): #gets measurement variance to use as R for kalman filter
	basicstandev = median_abs_deviation(capturedprobeRSSIs, scale = "normal")
	kalmanR = basicstandev ** 2
	print("Kalman Reference RSSI: ", kalmanR)

def getLDPLbaseline(capturedprobeRSSIs):
	cleansamples = iqr(capturedprobeRSSIs)
	LDPLbaseline = np.mean(cleansamples)
	print("LDPL RSSI0: ", LDPLbaseline)

def getRSSI(pkt, RadioTap, Dot11, packetcount):
	if pkt.haslayer(Dot11) and pkt.haslayer(RadioTap):
		if pkt[Dot11].addr2 == samplemac:
			RSSIsample = pkt.dBm_AntSignal
			capturedprobeRSSIs.append(RSSIsample)
			packetcount += 1
			print("Samples captured: ", packetcount)
		if packetcount > 1500:
			sniffer.stop() #stops sniffing at 1500 packets
			getRSSI(capturedprobeRSSIs, RadioTap, Dot11, packetcount)
			getLDPLbaseline(capturedprobeRSSIs)


sniffer = AsyncSniffer(iface = "wlan1mon", prn = getRSSI, store = 0)
sniffer.start()