verse = "If you can keep your head when all about you\n  Are losing theirs and blaming it on you,\nIf you can trust yourself when all men doubt you,\n  But make allowance for their doubting too;\nIf you can wait and not be tired by waiting,\n  Or being lied about, don’t deal in lies,\nOr being hated, don’t give way to hating,\n  And yet don’t look too good, nor talk too wise:"
print(verse)

print("\nThe length of the string variable verse is {}".format(len(verse)))

print("\nThe index of the first occurrence of the word 'and' in verse is {}".format(verse.find('and')))

print("\nThe index of the last occurrence of the word 'you' in verse is {}".format(verse.rfind('you')))

print("\nThe count of occurrences of the word 'you' in the verse is {}".format(verse.count('you')))