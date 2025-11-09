sudo apt install xinetd telnetd -y
sudo nano /etc/xinetd.d/telnet

make sure:
service telnet
{
    disable = no
    flags = REUSE
    socket_type = stream
    wait = no
    user = root
    server = /usr/sbin/in.telnetd
    log_on_failure += USERID
}


sudo systemctl restart xinetd
sudo systemctl enable xinetd

telnet localhost