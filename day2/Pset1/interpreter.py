x , y, z = (input("Expression : ", )).split()

x = int(x)
y = y.strip()
z = int(z)

match y:
    case "+":
        print(f"{x + z:.1f}")
    case "-":   
        print(f"{x - z:.1f}")
    case "*":
        print(f"{x * z:.1f}")
    case "/":
        print(f"{x / z:.1f}")