import sys
import time

text = "starting the metasploit framework consol..."
art = r"""

 $$$$$$\            $$$$$$$\                       $$\     
$$$ __$$\           $$  __$$\                      $$ |    
$$$$\ $$ |$$\   $$\ $$ |  $$ | $$$$$$\   $$$$$$\ $$$$$$\   
$$\$$\$$ |\$$\ $$  |$$$$$$$  |$$  __$$\ $$  __$$\\_$$  _|  
$$ \$$$$ | \$$$$  / $$  __$$< $$ /  $$ |$$ /  $$ | $$ |    
$$ |\$$$ | $$  $$<  $$ |  $$ |$$ |  $$ |$$ |  $$ | $$ |$$\ 
\$$$$$$  /$$  /\$$\ $$ |  $$ |\$$$$$$  |\$$$$$$  | \$$$$  |
 \______/ \__/  \__|\__|  \__| \______/  \______/   \____/ 
 
 """

print(art)
while True:
    for i in range(len(text)):
        animate = (text[:i] + text[i].upper() + text[i+1:])
        sys.stdout.write("\r" + animate)
        sys.stdout.flush()
        time.sleep(0.1)
