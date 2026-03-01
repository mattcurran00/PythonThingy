import sys

#main
def main():
    #intialise variables for io files
    input = sys.argv[1]
    output = sys.argv[2]
    tag = '##' #setting variable for the tag, not absolutely jecessary
    #open first file with read perm, second file with write
    with open(input, 'r') as fInput, open (output, 'w') as fOutput:

        #variable to store what problem is being worked with
        #handy for indexing
        currentId = None

        #loop through the file line by line
        for line in fInput:
            #WHAT THIS DOES
            #for loop is used to iterate through each line of the input file
            #when a header is found, header is taken and is passed through the logic below
            #currentid can be used to define what method should be called to solve the problem
            #that we're currently on
            #the result is written to the outpit file
            #repeat process

            #strip to getr rid of whitespace
            line = line.strip()

            #skips blank files
            #wouldn't be necessary for fuill blocks of text but only way it would work
            if not line:
                continue

            #detect start of an ew section
            if line.startswith(tag):

                #bit of formattin so that the hashtags are replaced
                #readabiltiy

                currentId = line.replace("##", "").strip()

                #write header into the outopit file
                fOutput.write(line + "\n")
                continue

            if currentId == "INI2":

                #cast to ints
                nums = line.split()
                a, b = int(nums[0]), int(nums[1])
                result = ini2(a, b)

                #write the answer ouvih
                fOutput.write(result + "\n")

            elif currentId == "INI3":
                parts = line.split('\t')
                s = parts[0]
                a, b, c, d = map(int, parts[1:])
                result = ini3(s, a, b, c, d)
                fOutput.write(result + "\n")

            elif currentId == "INI4":
                nums = line.split()
                a, b = int(nums[0]), int(nums[1])
                result = ini4(a, b)
                fOutput.write(result + "\n")

            elif currentId == "INI6":
                #call methof and return the string
                #will have multiple lines, come back to this
                result = ini6(line)

                #write
                fOutput.write(result + "\n")

            elif currentId == "DNA":
                result = dna(line)
                fOutput.write(result + "\n")

            elif currentId == "RNA":
                result = rna(line)
                fOutput.write(result + "\n")

def ini2(a, b):
    #find hypotenuse
    result = a ** 2 + b ** 2
    #cast result to string to work with writing out
    return str(result)


def ini3(passed, a, b, c, d):
    #slice the string to get substringns
    part1 = passed[a : b + 1]
    part2 = passed[c : d + 1]

    #formatting
    return part1 + " " + part2

def ini4(a, b):
    #counter
    Sum = 0
    #check ecen or odd
    for i in range(a, b + 1):
        if i % 2:
            Sum += i

    #cast string to shut up pycharm
    return str(Sum)


def ini6(passed):
    #split the words on the spaces so we have distict dict elements
    eachWord = passed.split()
    #make stupid dictionary
    wCount = {}

    #iterate through and 'ave a look
    for word in eachWord:
        #incement
        if word in wCount:
            wCount[word] += 1

        #if the word hasnt been seen yet add it to the dict with a coubt
        else:
            wCount[word] = 1
    #initialise list so dict can be converted back to a string
    #bc pycharm still wont SHUT UP
    resultLines = []
    for key, value in wCount.items():
        resultLines.append(f"{key} {value}")

    #returning the list of lines as one string so that main fucking works
    return "\n".join(resultLines)


def dna(passed):
    a = 0
    c = 0
    g = 0
    t = 0
    #iterate thorughand count how nmany of +each
    for letter in passed:
        if letter == "A":
            a += 1
        elif letter == "C":
            c += 1
        elif letter == "G":
            g += 1
        elif letter == "T":
            t += 1

    #returning the founts of each
    return f"{a} {c} {g} {t}"

def rna(passed):
    #change all occurences of t to u
    return passed.replace("T", "U")


if __name__ == '__main__':
    main()




