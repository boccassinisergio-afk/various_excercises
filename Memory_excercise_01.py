import re
import csv
import json
from datetime import datetime

FILENAME = 'data.csv'
JSON_NAME = 'data.json'
FILEHEADER = ['Nome', 'Numero', 'Data']
dict_to_export = [] # è una lista per comodità di esportazione in json qualora avessimo piu righe nel csv
NAME_PATTERN = re.compile(r"[A-Za-z'éè]+[A-Za-z'éè]+(?:\s+[A-Za-z'éè]+)+")
DATA_PATTERN = re.compile(r"(0[1-9]|[12]\d|3[01])/(0[1-9]|1[0-2])/\d{4}")
NUMBER_PATTERN = re.compile(r"(?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d+)?")

def file_validator(filename):
    try:
        with open(filename, 'r') as file: #se il file esiste, lo leggo e invio la singola riga alle def che parsano
            print('FILE ESISTENTE - LO LEGGO')
            reader = csv.DictReader(file)
            for row in reader:
                record = {
                    'Nome': parse_name(row['Nome']),
                    'Numero': parse_number(row['Numero']),
                    'Data': parse_data(row['Data'])
                }
                
                dict_to_export.append(record)
            return dict_to_export
                                      
    except:
        print('FILE NON ESISTENTE')
        
def parse_name(row):
    parsed_name = NAME_PATTERN.search(row)
    return parsed_name.group()

def parse_number(row):
    parsed_number = NUMBER_PATTERN.search(row)
    return parsed_number.group()

def parse_data(row):
    parsed_data = DATA_PATTERN.search(row)
    if parsed_data is not None:
        extracted_data = parsed_data.group(0)
        return data_validator(extracted_data)
    
def data_validator(extracted):
    try:
        valid_data = datetime.strptime(extracted, '%d/%m/%Y')
        return extracted
    except:
        print('DATA ERRATA')
        
def file_to_export(dict_to_export):
    with open(JSON_NAME, 'w', encoding='utf-8') as f:
        json.dump(dict_to_export, f, indent=4)
    
def main():
    file_validator(FILENAME) # verifichiamo se il file csv esiste o meno
    file_to_export(dict_to_export) # esportiamo il dict aggiornato in un json
    
    
main()


