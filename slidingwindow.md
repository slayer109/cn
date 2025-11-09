# Sliding Window TCP Simulation (Simplified)

# Create simulator object
set ns [new Simulator]

# Open trace and nam files
set nf [open sliding.nam w]
$ns namtrace-all $nf
set f [open sliding.tr w]
$ns trace-all $f

# Create two nodes
set n0 [$ns node]
set n1 [$ns node]

# Create duplex link between nodes
$ns duplex-link $n0 $n1 0.2Mb 200ms DropTail
$ns queue-limit $n0 $n1 10

# Setup TCP agent with fixed sliding window size
set tcp [new Agent/TCP]
$tcp set windowInit_ 4
$tcp set maxcwnd_ 4
$ns attach-agent $n0 $tcp

# Create TCP sink
set sink [new Agent/TCPSink]
$ns attach-agent $n1 $sink
$ns connect $tcp $sink

# Create FTP application over TCP
set ftp [new Application/FTP]
$ftp attach-agent $tcp

# Start and stop simulation events
$ns at 0.1 "$ftp start"
$ns at 3.0 "$ftp stop"
$ns at 3.5 "finish"

# Define finish procedure
proc finish {} {
    global ns nf f
    $ns flush-trace
    close $nf
    close $f
    exec nam sliding.nam &
    exit 0
}

# Run simulation
$ns run
