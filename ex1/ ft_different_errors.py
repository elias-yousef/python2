def garden_operations() -> None:
	print("=== Garden Error Types Demo ===")
	try:
		print("Testing ValueError...")
		int("abc")
	except ValueError:
		print("Caught ValueError: invalid literal for int()")
	try:
		print("Testing ZeroDivisionError...")
		10 / 0
	except ZeroDivisionError:
		print("Caught ZeroDivisionError: division by zero")
	try:
		print("Testing FileNotFoundError...")
		open("missing.txt", "r")
	except FileNotFoundError:
		print("Caught FileNotFoundError: No such file ’missing.txt’")
	try:
		print("Testing KeyError...")
		garden = {"tomato": 1}
		print(garden["lettuce"])
	except KeyError:
		print("Caught KeyError: ’missing_plant’")
	try:
		# what can i add here??
		print("Testing multiple errors together...")
	except:
		print("Caught an error, but program continues!")
	print("All error types tested successfully!")

garden_operations()
