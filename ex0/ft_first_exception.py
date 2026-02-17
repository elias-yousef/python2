def check_temperature(temp_str: str) -> int:
	try:
		temp_num = int(temp_str)
		if temp_num < 0:
			print(f"Error: {temp_num}°C is too cold for plants (min 0°C)")
		elif temp_num > 40:
			print(f"Error: {temp_num}°C is too hot for plants (max 40°C)")
		else:
			print(f"Temperature {temp_num}°C is perfect for plants!")
			return temp_num
	except ValueError:
		print(f"Error: {temp_str} is not a valid number")

def test_temperature_input():
	print("=== Garden Temperature Checker ===")
	check_temperature("-15")
	check_temperature("dcd")
	check_temperature("20")
	check_temperature("111")
	print("All tests completed - program didn’t crash!")
