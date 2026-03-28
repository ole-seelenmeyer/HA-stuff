import sys, socket, struct

host = sys.argv[1]
port = int(sys.argv[2])
path = sys.argv[3]
value = int(sys.argv[4])

# OSC senden
path_b = path.encode() + b'\x00'
while len(path_b) % 4: path_b += b'\x00'
tag = b',i\x00\x00'
val = struct.pack('>i', value)
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.sendto(path_b + tag + val, (host, port))
sock.close()

# HA input_select aktualisieren bei Farb-Buttons
farben = ['rot', 'gruen', 'blau', 'amber', 'weiss', 'pink']
parts = path.strip('/').split('/')

if len(parts) >= 3 and parts[-1] in farben:
    gruppe = '_'.join(parts[1:-1])
    farbe = parts[-1]
    entity = f"input_select.qlc_{gruppe}_farbe"

    try:
        import urllib.request, json
        url = "http://localhost:8123/api/services/input_select/select_option"
        headers = {
            "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiI0YjcxMmUxYTNlOTU0OTkyOTAyMjQ4Yzg4Yzg5M2U0OSIsImlhdCI6MTc3MzQyNTI2MSwiZXhwIjoyMDg4Nzg1MjYxfQ.c0nD02bqdLpJCTBvPnhLqqjd09HaANILi1BErDnJSTc",
            "Content-Type": "application/json"
        }
        data = json.dumps({"entity_id": entity, "option": farbe}).encode()
        req = urllib.request.Request(url, data=data, headers=headers, method='POST')
        urllib.request.urlopen(req, timeout=2)
    except:
        pass
