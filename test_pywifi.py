import pywifi
from pywifi import const

wifi = pywifi.PyWiFi()
interface = wifi.interfaces()[0]
print("status 4:", const.IFACE_CONNECTED == 4)

profile = pywifi.Profile()
print("akm type:", type(profile.akm))
