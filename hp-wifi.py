import ssl
import getpass
import urllib.request
import urllib.error
import binascii
import base64

url = "https://192.168.223.1/IoMgmt/Adapters/Wifi0/Profiles/Active"


def to_bytes_utf8(value):
    if isinstance(value, bytes):
        return value
    return value.encode("utf-8")


username = input("Login [admin]: ").strip() or "admin"
pin = getpass.getpass("Printer PIN: ")

basic_auth = base64.b64encode(
    to_bytes_utf8(f"{username}:{pin}")
).decode("ascii")

ssid = input("SSID: ")
password = getpass.getpass("WiFi password: ")

passPhraseXml = """<io:Profile xmlns:io="http://www.hp.com/schemas/imaging/con/ledm/iomgmt/2008/11/30" xmlns:dd="http://www.hp.com/schemas/imaging/con/dictionaries/1.0/" xmlns:wifi="http://www.hp.com/schemas/imaging/con/wifi/2009/06/26" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://www.hp.com/schemas/imaging/con/ledm/iomgmt/2008/11/30 ../../schemas/IoMgmt.xsd http://www.hp.com/schemas/imaging/con/dictionaries/1.0/ ../../schemas/dd/DataDictionaryMasterLEDM.xsd"><io:AdapterProfile><io:WifiProfile><wifi:SSID>%s</wifi:SSID><wifi:CommunicationMode>%s</wifi:CommunicationMode><wifi:EncryptionType>%s</wifi:EncryptionType><wifi:AuthenticationMode>%s</wifi:AuthenticationMode></io:WifiProfile></io:AdapterProfile></io:Profile>"""

keyInfoXml = """<io:KeyInfo><io:WpaPassPhraseInfo><wifi:RsnEncryption>AESOrTKIP</wifi:RsnEncryption><wifi:RsnAuthorization>autoWPA</wifi:RsnAuthorization><wifi:PassPhrase>%s</wifi:PassPhrase></io:WpaPassPhraseInfo></io:KeyInfo>"""

communication_mode = "infrastructure"
encryption_type = "WPA2"
authMode = encryption_type

pos = passPhraseXml.find("</io:WifiProfile>")

ppXml = (
    passPhraseXml[:pos]
    + keyInfoXml
    + passPhraseXml[pos:]
) % (
    binascii.hexlify(to_bytes_utf8(ssid)).decode("utf-8"),
    communication_mode,
    encryption_type,
    authMode,
    binascii.hexlify(to_bytes_utf8(password)).decode("utf-8")
)

request = urllib.request.Request(
    url,
    data=ppXml.encode("utf-8"),
    headers={
        "Content-Type": "text/xml; charset=utf-8",
        "Authorization": "Basic " + basic_auth
    },
    method="PUT"
)

context = ssl._create_unverified_context()

try:
    with urllib.request.urlopen(request, context=context, timeout=30) as response:
        print("HTTP:", response.status)
        print("Headers:", response.headers)
        body = response.read()
        print("Body:", body.decode("utf-8", errors="replace"))

except urllib.error.HTTPError as e:
    print("HTTP error:", e.code)
    print(e.read().decode("utf-8", errors="replace"))

except Exception as e:
    print("Error:", e)
