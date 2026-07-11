import subprocess
import sys

p1 = subprocess.Popen([sys.executable, 'app.py\stream.py'])
p2 = subprocess.Popen([sys.executable, 'app.py\image_consumer.py'])
#This .py file just allows both the producer and consumer to run at the same time.
p1.wait()
p2.wait()


