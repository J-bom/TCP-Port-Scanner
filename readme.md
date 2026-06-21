<h1 align="center" id="title">TCP port scanner</h1>

<p align="center"><img src="https://socialify.git.ci/J-bom/TCP-Port-Scanner/image?name=1&owner=1&pattern=Transparent&theme=Auto" alt="project-image"></p>

<p id="description">A port scanner for open TCP ports on a target machine using a range of ports/input from a text file. Lets you check which ports are open on your own network, or scan a different network (with consent). WARNING: this tool was made for educational and experimental use only. It will not be effective for real testing due to hardcoded timers and countdowns that prevent it from being used as a DoS tool. If you would like to try scanning a target outside of your own network, please use scanme.nmap.org, which is provided to test exactly these kinds of tools.</p>

  
  
<h2>🧐 Features</h2>

Here are some of the project's best features:

*   Checks whether any port is open on an IP address/domain over TCP
*   SYN mode for faster scanning (does not complete the three-way handshake)
*   Full-connect mode that completes the three-way handshake to verify an open port
*   Saves results to an output text file for later use

<h2>🛠️ Installation Steps:</h2>

<p>1. Clone the repo</p>

```
git clone https://github.com/J-bom/TCP-Port-Scanner.git
```

<p>2. Change into the project directory</p>

```
cd TCP-Port-Scanner
```

<p>3. Install dependencies</p>

```
pip install -r requirements.txt
```

<p>4. Run the project</p>

```
python scanner.py
```

<h2>⚙️ Usage</h2>

```
USAGE: python scanner.py [ip]
flags:
-r [range (for example 1-999)]: scans in given range
-f [file_path]: scans from given ports in file
-s: scans in syn only mode (does not complete three way handshake) [on Linux you may need to run this as a superuser for scapy to work]
-o: writes open ports to local file
```
