# TODO; My functions
# Question 1

#how frequent a letter appears in a word
def find_lower(ch, pat):
    for j in range(len(pat)):
        if ch == pat[j]:
            return j
    return -1
def find_upper(ch, pat):
    for j in range(len(pat)):
        if ch == pat[j]:
            return j
    return -1
def find_num(ch, pat):
    for j in range(len(pat)):
        if ch == pat[j]:
            return j
    return -1
def find_other(ch, pat):
    for j in range(len(pat)):
        if ch == pat[j]:
            return j
    return -1
def find_index(letterlst, string, index):
    for i in range(len(letterlst)):
        if string[index] == letterlst[i]:
                    reference = i
    return reference


def frequency_analysis(string):
    PAT_LOWER = "abcdefghijklmnopqrstuvwxyz"
    PAT_UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    PAT_NUM = "0123456789"
    PAT_OTHER = "`-=[];',./~!@#$%^&*()_+{|}:<>?\ "
    totallst = []
    letterlst = []
    numlst = []
    count = 1
    if (len(string) == 0):
        totallst += [letterlst, numlst]
        return totallst
    letterlst += string[0]
    numlst += [count]
    for i in range(1, len(string)):
        lower = find_lower(string[i], PAT_LOWER)
        upper = find_upper(string[i], PAT_UPPER)
        num = find_num(string[i], PAT_NUM)
        other = find_other(string[i], PAT_OTHER)
        statement = 0 #False
        if lower != -1:
            for f in range(len(letterlst)):
                if string[i] == letterlst[f]:
                    statement = 1 #True
            if statement != 1:
                letterlst += [string[i]]
                numlst += [count]
            else:
                reference = find_index(letterlst, string, i)
                numlst[reference] = numlst[reference] + 1
            

        if upper != -1:
            for f in range(len(letterlst)):
                if string[i] == letterlst[f]:
                    statement = 1 #True
            if statement != 1:
                letterlst += [string[i]]
                numlst += [count]
            else:
                reference = find_index(letterlst, string, i)
                numlst[reference] = numlst[reference] + 1
        if num != -1:
            for f in range(len(letterlst)):
                if string[i] == letterlst[f]:
                    statement = 1 #True
            if statement != 1:
                letterlst += [string[i]]
                numlst += [count]
            else:
                reference = find_index(letterlst, string, i)
                numlst[reference] = numlst[reference] + 1
        if other != -1:
            for f in range(len(letterlst)):
                if string[i] == letterlst[f]:
                    statement = 1 #True
            if statement != 1:
                letterlst += [string[i]]
                numlst += [count]
            else:
                reference = find_index(letterlst, string, i)
                numlst[reference] = numlst[reference] + 1
        count = 1
    totallst += [letterlst, numlst]
    return totallst

#Question 2
#sorting based on bubble and shaker sort
#2.1
def minimum(lst):
    statement = 1 #True
    for i in range(len(lst) - 1):
       if lst[i] > lst[i + 1]:
           statement = 0 #False
           return statement
    return statement

def bubble_sort(lst):
    x = 1
    if len(lst) == 0:
        return lst
    while (x > 0):
        statement = minimum(lst)
        original = 0

        for i in range(len(lst) - 1):
            if lst[i] > lst[i + 1]:
                original = lst[i + 1]
                lst[i + 1] = lst[i]
                lst[i] = original
        if statement == 1:
            return lst

        x += 1

#2.2
def shaker_sort(lst):
    x = 1
    if len(lst) == 0:
        return lst
    while (x > 0):
        statement = minimum(lst)
        original = 0

        for i in range(len(lst) - 1):
            if lst[i] > lst[i + 1]:
                original = lst[i + 1]
                lst[i + 1] = lst[i]
                lst[i] = original
        for a in range(len(lst) - 2, 0, -1):
            if lst[a] < lst[a - 1]:
                original = lst[a - 1]
                lst[a - 1] = lst[a]
                lst[a] = original
        if statement == 1:
            return lst

        x += 1

#Question 3
#letter frequency again but the frequencies are sorted
def find_lower(ch, pat):
    for j in range(len(pat)):
        if ch == pat[j]:
            return j
    return -1
def find_upper(ch, pat):
    for j in range(len(pat)):
        if ch == pat[j]:
            return j
    return -1
def find_num(ch, pat):
    for j in range(len(pat)):
        if ch == pat[j]:
            return j
    return -1
def find_other(ch, pat):
    for j in range(len(pat)):
        if ch == pat[j]:
            return j
    return -1
def find_index(letterlst, string, index):
    for i in range(len(letterlst)):
        if string[index] == letterlst[i]:
                    reference = i
    return reference
def minimum(lst):
    statement = 1 #True
    for i in range(len(lst) - 1):
       if lst[i] > lst[i + 1]:
           statement = 0 #False
           return statement
    return statement
def lst_sort(numlst, letterlst):
    x = 1
    totallst = [letterlst, numlst]
    while (x > 0):
        statement = minimum(numlst)
        originalnum = 0
        originalletter = 0

        for i in range(len(numlst) - 1):
            if numlst[i] > numlst[i + 1]:
                originalnum = numlst[i + 1]
                originalletter = letterlst[i + 1]
                numlst[i + 1] = numlst[i]
                letterlst[i + 1] = letterlst[i]
                numlst[i] = originalnum
                letterlst[i] = originalletter
        if statement == 1:
            return totallst

        x += 1


def sorted_frequencies(string):
    PAT_LOWER = "abcdefghijklmnopqrstuvwxyz"
    PAT_UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    PAT_NUM = "0123456789"
    PAT_OTHER = "`-=[];',./~!@#$%^&*()_+{|}:<>?\ "
    totallst = []
    letterlst = []
    numlst = []
    count = 1
    if (len(string) == 0):
        totallst += [letterlst, numlst]
        return totallst
    letterlst += string[0]
    numlst += [count]
    for i in range(1, len(string)):
        lower = find_lower(string[i], PAT_LOWER)
        upper = find_upper(string[i], PAT_UPPER)
        num = find_num(string[i], PAT_NUM)
        other = find_other(string[i], PAT_OTHER)
        statement = 0 #False
        if lower != -1:
            for f in range(len(letterlst)):
                if string[i] == letterlst[f]:
                    statement = 1 #True
            if statement != 1:
                letterlst += [string[i]]
                numlst += [count]
            else:
                reference = find_index(letterlst, string, i)
                numlst[reference] = numlst[reference] + 1
            

        if upper != -1:
            for f in range(len(letterlst)):
                if string[i] == letterlst[f]:
                    statement = 1 #True
            if statement != 1:
                letterlst += [string[i]]
                numlst += [count]
            else:
                reference = find_index(letterlst, string, i)
                numlst[reference] = numlst[reference] + 1
        if num != -1:
            for f in range(len(letterlst)):
                if string[i] == letterlst[f]:
                    statement = 1 #True
            if statement != 1:
                letterlst += [string[i]]
                numlst += [count]
            else:
                reference = find_index(letterlst, string, i)
                numlst[reference] = numlst[reference] + 1
        if other != -1:
            for f in range(len(letterlst)):
                if string[i] == letterlst[f]:
                    statement = 1 #True
            if statement != 1:
                letterlst += [string[i]]
                numlst += [count]
            else:
                reference = find_index(letterlst, string, i)
                numlst[reference] = numlst[reference] + 1
        count = 1
    totallst = lst_sort(numlst, letterlst)
    return totallst

def main():
    # TODO; Test my functions
    print(frequency_analysis("Hello"))
    print(bubble_sort([4,2,4,1]))
    print(shaker_sort([4,4,2,1]))
    print(sorted_frequencies("Hello"))
    pass


if __name__ == "__main__":
    main()
