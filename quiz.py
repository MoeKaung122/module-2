score = 0

print('01 : is anterica a cold place or hot? :')
ans1 = input()

if ans1 == 'cold':
    score += 1
else:
    print('wrong answer')

print('02 :what is capital city of japan? :')
ans2 = input()

if ans2 == 'tokyo':
    score += 1
else:
    print('wrong answer')

print('03 : who is the king of jungle? :')
ans3 = input()

if ans3 == 'lion':
    score += 1
else:
    print('wrong answer')


print('your score is ', score)