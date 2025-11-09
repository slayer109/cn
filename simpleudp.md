# Create simulator object
set ns [new Simulator]

# Setup trace and NAM output
set nam [open out_udp.nam w]
$ns namtrace-all $nam

set trace [open trace_udp.tr w]
$ns trace-all $trace

# Create nodes
set n0 [$ns node]
set n1 [$ns node]

# Setup duplex link between nodes
$ns duplex-link $n0 $n1 1Mb 10ms DropTail

# Setup UDP agent and Null sink
set udp [new Agent/UDP]
$ns attach-agent $n0 $udp

set null [new Agent/Null]
$ns attach-agent $n1 $null

# Connect UDP and sink
$ns connect $udp $null

# Create CBR application over UDP
set cbr [new Application/Traffic/CBR]
$cbr set packetSize_ 512
$cbr set interval_ 0.05
$cbr attach-agent $udp

# Schedule start/stop times
$ns at 0.5 "$cbr start"
$ns at 4 "$cbr stop"
$ns at 4.5 "finish"

# Define finish procedure
proc finish {} {
    global ns nam trace
    $ns flush-trace
    close $nam
    close $trace
    exec nam out_udp.nam &
    exit 0
}

# Run simulation
$ns run
