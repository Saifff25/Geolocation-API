import urllib.parse , urllib.request
import ssl , json

serviceurl='https://py4e-data.dr-chuck.net/opengeo?'
ctx = ssl.create_default_context()
ctx.check_hostname= False
ctx.verify_mode = ssl.CERT_NONE
while True:
    address = input("Enter a Location:")
    if len(address) <1: break

    address = address.strip()
    parms = dict()
    parms['q'] = address

    url = serviceurl + urllib.parse.urlencode(parms)

    print("Retrieving..",url)
    uh = urllib.request.urlopen(url, context=ctx)
    data = uh.read().decode()
    print('Retrieved!',len(data),'Characters!'),(data[:20].replace('\n',' '))

    try:
        js = json.loads(data)
    except:
        js = None

    #print(json.dumps(js, indent=4))
    print('Latitude:',js['features'][0]['properties']['lat'])
    print('Longitude:', js['features'][0]['properties']['lon'])
    print('Address:', js['features'][0]['properties']['formatted'])

