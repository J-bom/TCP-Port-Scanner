<h1 align="center" id="title">TCP port scanner</h1>

<p align="center"><img src="https://socialify.git.ci/J-bom/TCP-Port-Scanner/image?name=1&amp;owner=1&amp;pattern=Transparent&amp;theme=Auto" alt="project-image"></p>

<p id="description">A port scanner for open TCP ports in a target machine using a range of ports/input from a text file. Allows the user to check which ports are open in their network or scan a different netwrok (with consent). WARNING: this tool was made for educational and experimntal use only. The tool will not be effective for actual testing due to hardcoded timers and countdowns to prevent a DOS attack. if you would like to try scanning on a target outside of your network please try it on scanme.nmap.org because it is made to test these kinds of tools.</p>

  
  
<h2>🧐 Features</h2>

Here're some of the project's best features:

*   Scan if any port is open in an ip address/domain to TCP connections
*   Use SYN mode for faster testing
*   Save your results in an output text file for later use

<h2>🛠️ Installation Steps:</h2>

<p>1. clone the repo</p>

```
git clone https://github.com/J-bom/TCP-Port-Scanner.git
```

<p>2. change into the project directory</p>

```
cd TCP-Port-Scanner
```

<p>3. install dependencies</p>

```
pip install -r requirements.txt
```

<p>4. run the project</p>

```
python scanner.py
```

<h2>⚙️ Usage</h2>

```
USAGE: python scanner.py [ip]
flags:
-r [range (for example 1-999)]: scans in given range
-f [file_path]: scans from given ports in file
-s: scans in syn only mode (does not complete three way handshake) [in linux systems, you may need to run this program as a super user for scapy to work.]
-o: writes open ports to local file
```

