import pywifi
from pywifi import const
import time

def test_crack():
    for i in range(100):
        wifi = pywifi.PyWiFi()
        interface = wifi.interfaces()[0]
        interface.disconnect()
        while interface.status() == 4:
            time.sleep(0.1)
        
        profile = pywifi.Profile()
        profile.ssid = "NonExistent"
        profile.auth = const.AUTH_ALG_OPEN
        profile.akm.append(const.AKM_TYPE_WPA2PSK)
        profile.cipher = const.CIPHER_TYPE_CCMP
        profile.key = "12345678"
        
        interface.remove_all_network_profiles()
        tmp_profile = interface.add_network_profile(profile)
        interface.connect(tmp_profile)
        
        start_time = time.time()
        while time.time() - start_time < 0.2:
            if interface.status() == 4:
                print("Connected")
                return True
            time.sleep(0.1)
    print("Done 100")

test_crack()
