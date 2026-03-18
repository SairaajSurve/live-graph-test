# Live Graphs Test

Back in my day we had to understand every line of code we wrote. Naive me was faced with a problem that I wasn’t able to find a good solution for back then.

## Problem

The objective was simple, read data from Arduino/XBEE, store it in a file and communicate it to a frontend using WebSockets. I found out that only one instance of the app was able to communicate with the Arduino/XBEE on the serial-port.

Here's the twofold problem:

1. The frontend had a lot of stuff going on (Live updating Tables, 2D Charts, 3D Charts, Interactive Map and a Model Visualization). Everything was getting updated after a data packet was received. This overloaded the application and caused a lot of lag.
2. The backend had to do reading, file writing (the most crucial part) and handling WebSocket. Naturally file writing was huge bottleneck and on top of that cutting corners was not an option. Also, processing lag meant a lot of allocated and waiting resources. So, I was risking crashes.

## Solution

The solution is rather simple: separate all tasks into their own processes and communicate the data using a offline store.

As simple as this solution is, this solves a problem which I did not even think of because I thought it was too difficult to solve. The problem was prioritizing the features of the frontend system. With the `interval` sysarg that is being passed to the code I can prioritize the 2D charts and de-prioritize the Interactive Map simply by starting the former with lower interval (higher data polling frequency) and started the latter with higher interval (lower data polling frequency). Without ever affecting the file writing. Even skipping and interpolating the data points is an option.

This elegant way of solving prioritization problem is what prompted me to write this.

After writing this all out I realized I have just implemented a Stone Age Man's Microservices with Kafka.

## Run command

`python gen.py | python gui.py --interval 20 | python gui.py --interval 2000`

(This is just a prototype so does not exactly simulate and there still optimizations to be done)
