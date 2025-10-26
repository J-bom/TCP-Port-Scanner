import sys
import time
import requests
import socket
from scapy.all import IP, TCP, sr1

open_ports = []




def file_scan(ip, file,issyn, new_file):
    global open_ports
    cnt = 0
    with open(file, 'r') as f:
        line = f.readline()
        while line != '':
            line = line.split()
            port = int(line[0])
            is_open = None
            if issyn:
                is_open = check_port_syn(ip, port)
            else:
                is_open = check_port(ip, port)
            print_ports(port, is_open)
            cnt += 1
            time.sleep(0.5)
            if cnt % 250 == 0: #anti dos messure
                time.sleep(60)
            line = f.readline()

def range_scan(ip, start, end, issyn,new_file):
    global open_ports
    cnt = 0

    for i in range(start,end):
        port = i
        is_open = None
        if issyn:
            is_open = check_port_syn(ip,port)
        else:
            is_open = check_port(ip,port)
        print_ports(port,is_open)
        cnt += 1
        time.sleep(0.5)
        if cnt % 250 == 0: #did i say alread that this is an anti dos messure?
            time.sleep(60)


def check_port(ip,port_number):
    global open_ports
    sock = socket.socket()
    sock.settimeout(0.5)
    try:
        sock.connect((ip,port_number))
        open_ports.append(str(port_number))
        return True
    except socket.timeout:
        return False

def check_port_syn(ip,port_number):
    #We scan! we don’t flood don’t ignore SYN-ACKs kids! whoever does that is a clown!!
    global open_ports
    syn_pkt = IP(dst=ip) / TCP(dport=port_number, flags='S')
    resp = sr1(syn_pkt, timeout=0.5, verbose=0)
    if resp:
        if resp.haslayer(TCP):
            flags = resp[TCP].flags
            if flags == 0x12:
                return True
            elif flags == 0x14:
                return False
            else:
                return None


def print_ports(port,is_open):
    if is_open == True:
        print(f'\033[92mport {port} is open!!')
    elif is_open == False:
        print(f'\033[91mport {port} is closed')
    else:
        print(f'\033[91mport {port} is suspected to be closed')


def write_to_file(file_name):
    global open_ports
    with open(file_name,"w") as f:
        for port in open_ports:
            f.write(port + '\n')

def main(ip,syn,method, toscan, out_file):
    if ip == 'this' or ip == '127.0.0.1' or ip == 'localhost':
        ip = requests.get('https://api.ipify.org').content.decode('utf8')
    else:
        ip = socket.getaddrinfo(ip, 0, 0, 0, 0)
        ip = ip[0][4][0]

    if method == 'f':
        file_scan(ip,toscan,syn,out_file)
        
    if method == 'r':
        toscan = toscan.split('-')
        range_scan(ip,int(toscan[0]), int(toscan[1]),syn,out_file)

    if out_file:
        write_to_file(f'open ports {ip}.txt')
    print(f'\033[0m')


if __name__ == '__main__':
    if len(sys.argv) < 2 or '--help' in sys.argv:
        print(("USAGE: python scanner.py [IP/DOMAIN]\n"
           "--help: prints this message\n"
           "-r [range (for example 1-999)]: scans in given range\n"
           "-f [file_path]: scans from given ports in file\n"
           "-s: scans in syn only mode (does not complete three way handshake\n"
           "-o: writes open ports to local file\n"))
    else:
        ip = sys.argv[1]
        method = None
        ports = None
        syn = False
        output_to_file = False
        if '-r' in sys.argv:
            method = 'r'
            try:
                ports = sys.argv[sys.argv.index('-r') + 1]
            except IndexError:
                print('invalid range argument.')
                quit()
        elif '-f' in sys.argv:
            method = 'f'
            try:
                ports = sys.argv[sys.argv.index('-f') + 1]
            except IndexError:
                print('invalid file argument.')
                quit()
        if '-s' in sys.argv:
            syn = True
        if '-o' in sys.argv:
            output_to_file = True
        if not ports or not method:
            print('invalid arguments.')
            quit()
        main(ip, syn, method, ports,output_to_file)