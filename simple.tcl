
#def sim 

    set ns [new Simulator]

#create nam and trace files

    set namt [open out.nam w]
    $ns namtrace-all $namt

    set tarce [open tarce.tr w]
    $ns trace-all $trace

#create nodes 

    set n0 [$ns node]
    set n1 [$ns node]

#attacj link between nodes 

    $ns duplex-link $n0 $n1 1Mb 10ms DropTail

#create tcp agent and attack to 0

    set tcp [new Agent/TCP]
    $ns attach-agent $n0 $tcp

#create tcp sinkl and attack to 1

    set sink [new Agent/TCPSink]
    $ns attach-agent $n1 $sink

#conncet tcp and sink 

    $ns connect $tcp $sink

#create ftp applcarion adn attack to tcp 

    set ftp [new Application/FTP]
    $ftp attack-agent $tcp

#start ftp,stop and fin 

    $ns at 0.5 "$ftp start"
    $ns at 4 "$ftp stop"
    $ns at 4.5 "finsih"

#fin proc 

    proc finish{}{
        global ns namt trace
        $ns flush-trace
        close $namt
        close $trace
        exec nam out.nam &
        exit 0
    }

    $ns run 