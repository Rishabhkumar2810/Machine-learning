color=input("Enter the color")

match color:
    case "Green":
        print("GO")
    case "Yellow":
        print("WAIT")
    case "RED":
        print("STOP")
    case _:
        print("Wrong Color")