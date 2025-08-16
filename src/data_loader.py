import pandas as pd


class AnimeDataLoader:
    def __init__(self,original_csv:str,processed_csv:str):
        self.original_csv = original_csv
        self.processed_csv = processed_csv

     # reading originnal csv , encoding in utf 8 ,skip bad depracited waringng will be skipped  and lastly drop none values rows
    def load_and_process(self):
     df = pd.read_csv (self.original_csv, encoding= 'utf-8',on_bad_lines='skip').dropna()

     # imp columns that r required
     required_cols = {'Name', 'Genres', 'sypnopsis'} 

     # suppose they are 5 columns in an one the column from reuiqred is missing then we get an output of missing coolumn in  output csv file  missing
     missing = required_cols - set(df.columns)
         
     if missing:
        raise ValueError("missing column in csv file") 
     
      # creating new column with title 
     df['combined_info'] = ( "Title:"+ df["Name"] + "..Overview: " + df["sypnopsis"] +"Genres: " +df["Genres"])

      # moving new comibined single column sending  into processed_csv with out creating new intdex
     df[['combined_info']].to_csv(self.processed_csv,index=False, encoding='utf-8')
     #output file to below
     return self.processed_csv