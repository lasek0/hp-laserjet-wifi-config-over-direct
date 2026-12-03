# hp-laserjet-wifi-config-over-direct
configuration of HP LaserJet printer to connect to your home wifi over printer's direct wifi AP (no USB cable needed)

1. read the PIN from label inside printer
2. poweron printer
3. connect to the printers wifi ap named DIRECT-11...
4. execute script: python3 hp-wifi.py
5. enter admin, pin from label, your wifi ssid, your wifi password
6. check response is 200 OK
7. click wifi button on printer
8. if wifi button led turns off then click it again

after all this, enter the printers IP in the webbrowser, go to network > wifi direct and turn off

tested on: HP LaserJet M110w

