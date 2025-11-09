
//to check who is on the netwrok any two 
sudo nmap -sn ipaddress //scan a particlar ip addr
sudo nmap -sn 192.168.0.0/24 //scan the subnet of 192.168.0.0
sudo nmap -A 192.168.0.101 //aggressive scan on an ip
sudo nnamp -O -sS -sV ipaddrees //do a port service and os scan of the ip

sudo nmap -p 1-1024 192.168.0.0/24 //scan the range or subnet for common port

//to check ports 
sudo nmap -sS --top-ports 30 192.168.0.101 -oN tcp_ports.nmap //top tcp ports

sudo nmap -sU 192.168.0.101 // udp scan 

//to check which serives are running 
sudo nmap -sV 192.168.0.101 -p22,80,443 -oN svc_versions.nmap

sudo nmap -A 192.168.0.102 -oA aggressive_scan 