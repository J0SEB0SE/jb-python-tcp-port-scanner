import socket
while True:
	print("enter thet target ip")
	while True:
		target = input("=>")
		try:
			ip = socket.gethostbyname(target)
			print("target exist")
			break
		except:
			print("target dose not exist")
			print("please try again by entering ip adress")
	print("do you want to scan a single port enter (s) or for range of ports enter (l)")
	while True:
		disi=input("=>")
		if disi.lower() == "s":
			break
		elif disi.lower() == "l":
			break
		else:
			print("!!! error on input only enter (s) for single port scan and (l) for range of ports")
	if disi.lower() == "s":
		print("enter ther port to scan")
		while True:
			try:
				port = int(input("=>"))
			except:
				print("please don't enter other character like a,b,c,d instead of port number")
				continue
			if port not in range(1,65536):
				print("invalid port input please try between 1 to 65535")
			elif port in range(1,65536):
				print("!!!starting scanning!!!")
				scan = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
				scan.settimeout(1)
				result = scan.connect_ex((ip,port))
				scan.close()
				if result==0:
					print(f"{port} port in {ip} is alive")
					break
				else:
					print(f"{port} port in {ip} not is alive")
					break
			else:
				pass
	elif disi.lower()=="l":
		print("enter thet staring port of the range")
		while True:
			try:
				start=int(input("=>"))
			except:
				print("please enter only intiger value in range of 1 to 65535")
				continue
			if start not in range(1,65536):
				print("please enter the number between 1 to 65535")
			elif start in range(1,65536):
				break
			else:
				pass
		print("enter the ending port for the range")
		while True:
			try:
				end=int(input("=>"))
			except:
				print("please enter only intiger value in range of 1 to 65535")
				continue	
			if start not in range(1,65536):
				print("please enter the number between 1 to 65535")
			elif start in range(1,65536):
				break
			else:
				pass
		print("!!!start scaning!!!")
		print(f"started scanning ports in target {ip}")
		for p in range(start, end):
			scan = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
			scan.settimeout(1)
			result = scan.connect_ex((ip,p))
			if result == 0:
				print(f"port number {p} is alive on target {ip}")
			elif result !=0 :
				print(f"port number {p} is not alive on target {ip}")
			else :
				pass
			scan.close()

