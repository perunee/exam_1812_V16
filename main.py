from cli import build_parser
import sys
from sorting import selection

def main(argv):
    parser = build_parser()
    args = parser.parse_args(sys.argv[1:])
    if args.command is None:
        try:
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
    values = args.values
    size = args.size
    step = args.step
    # print_list(values)
    # print(step)
    new = razb_na_otr(values,size,step)
    new_new = new.copy() 
    is_int(new)
    print_list(new)  
    if new:
        selection(new)
        print_list(q(new,new_new))
    return 0


def razb_na_otr(values,size,step):
    if step == None:
        step = size
    aaa = []
    q = len(values)%step
    for i in range(0,len(values)//step+step-1,step):
        new = values[i:i+size]
        if len(new) == size:
            aaa.append(sum(new)/len(new))
    if q != 0:
        while q != 0:
            q-=1

        new = [] 
        for i in range(0,q+1):
            new.append(values[-i-1])
        aaa.append(sum(new)/len(new))

    return aaa

def is_int(array):
    for i in range(0,len(array)):
        if array[i] % 1 == 0:
            array[i] = int(array[i])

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
    for i in new :
        for j in range(len(new_new)):
            if new_new[j] == i:
                if j+1 in a:
                    continue
                else:
                    a.append(j+1)
    return a 


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))  