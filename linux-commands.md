ifconfig:

displays all network interfaces there ip address, mac address and status ie if there are up(active) or down(off)

ping url:
send ICMP echo command to the host and verify network connectivilty and measure latency 

traceroute url:
show the path ie the router/hops a packets takes to reach its destination 

netstat -tulnp:
gets the current active tcp and udp ports,listing sockets and associated process

route -n:

shows the kernal routing table showing network gateways and interfaces

nslookup url:
querys dns server to get the ip address of a domain name 

dig url:
performs advance dns query and shows look up 

hostname and hostname -I:
to get the hostname and ipaddress 

arp -n:
to show the arp address resultion protocol cache to mapping mac to ipaddress 

curl -I url:
to check connectity to a web server and to get header files 
