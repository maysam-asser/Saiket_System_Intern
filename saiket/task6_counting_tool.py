from collections import Counter

def analyze_file(filename):
 try:
  with open(filename,'r',encoding='utf-8') as f:
   text = f.read()
 except FileNotFoundError:
  print(f"File '{filename}' not found.")
  return
 except Exception as e:
  print("Error reading file:",e)
  return

 #  count line num. 
 lines = text.splitlines()
 line_count=len(lines)

 # counting char. and also spaces are included 
 char_count = len(text)

 # counting words
 words=text.split()
 word_count = len(words)

 # word frequency as lowercased and stripped
 word_freq=Counter(w.lower().strip('.,!?()[]') for w in words)

 print("\nWord Count Analysis")
 print("Total Lines      :",line_count)
 print("Total Characters :", char_count)
 print("Total Words      :",word_count)

 print("\nTop 5 Most Common Words:")
 for w,f in word_freq.most_common(5):
     print(" -",w,":",f,"times")


print("Word Count Tool")
filename=input("Enter the filename (you could use sample.txt I provided): ").strip()
analyze_file(filename)
