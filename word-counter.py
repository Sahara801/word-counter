import string

cv = input("Paste the CV text: ")
keywords = input("Enter the keywords for the job (comma separated): ").lower()

cv = cv.translate(str.maketrans("", "", string.punctuation))
words = cv.lower().split()

count = {}
for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1

keyword_list = [k.strip() for k in keywords.split(",")]
found = 0

print("\nKeyword check")
for k in keyword_list:
    if k in count:
        print(f"{k}: FOUND ({count[k]} times)")
        found += 1
    else:
        print(f"{k}: MISSING")

match = found / len(keyword_list) * 100
print(f"Match: {found}/{len(keyword_list)} keywords ({match:.0f}%)")