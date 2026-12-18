from cli import build_parser
import sys
import arrays, sortinga

def main(argv):
    parser = build_parser()
    args = parser.parse_args(sys.argv[1:])
    if args.command is None:
        parser.print_help()
        return 0

    try:
        if args.command =="sr":
            return sr(args)

    except (ValueError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1
    except (OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 2
    except (KeyError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 3




def sr(args):
    values = arrays.get_array(args.value)
    size = args.size

    # print_list(values)
    new = razb_na_otr(values,size)
    new_new = new.copy() 
    print_list(new)  
    sortinga.selection(new)
    print_list(q(new,new_new))
    return 0


def razb_na_otr(values,size):
    aaa = []
    q = len(values)%size
    for j in range(len(values)//size): 
        new = [] 
        for i in range(size):
            new.append(values[i+ j*size])
        aaa.append(sum(new)/len(new))
    if q != 0:
        for j in range(size,0,-1):
            new = [] 
            for i in range(j):
                new.append(values[-i])
            aaa.append(sum(new)/len(new))
            break

    return aaa


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()

def q(new,new_new):
    a = []
    for i in new:
        for j in range(len(new_new)):
            if new_new[j] == i:
                if j+1 in a:
                    continue
                else:
                    a.append(j+1)
    return a 


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))  