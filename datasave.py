# importing csv library
import csv

def save_to_csv(data, filename = "scrapingdata.csv"):
  with open(filename, 'a', newline ='', encoding = "utf-8") as file:
    writer = csv.writer(file)
    # if file is empty, write header at first
    if file.tell() == 0:
      writer.writerow(["Nama"])
    for row in data:
      writer.writersow([row])