import time
from scapy.all import Dot11, Dot11ProbeReq, Dot11Elt, RadioTap, get_if_hwaddr, sendp

interface = "wlan1"
targetssid = "pee pee"
ownmac = get_if_hwaddr(interface)

firstmacbyte = int(ownmac.split(":")[0], 16)
unicast = (firstmacbyte & 0b01) == 0 #checks for unicast
islocal = (firstmacbyte & 0b10) == 2 #checks for local

txinterval = 0.1 #interval between transmissions
packetcount = 1700 #amount of packets to transmit

radiotap = RadioTap()
#construct frame
dot11 = Dot11(type = 0, subtype = 4, addr1 = "ff:ff:ff:ff:ff:ff", addr2 = ownmac, addr3 = "ff:ff:ff:ff:ff:ff", SC = 0)
probereq = Dot11ProbeReq()

#add necessary information for validity
samplessid = Dot11Elt(ID = "SSID", info = targetssid.encode(), len = len(targetssid))
supportedrates = Dot11Elt(ID = "Rates", info = b"\x82\x84\x8b\x96\x0c\x12\x18\x24") #1, 2, 5.5, 11, 6, 9, 12, 18 Mbps

finalframe = radiotap / dot11 / probereq / samplessid / supportedrates

if unicast and islocal: #check if will work
	sendp(finalframe, iface = interface, inter = txinterval, count = packetcount, verbose = False)
	print("complete") #gauge completion
else:
	print("oops the dongles a bit wonky")
	exit()

