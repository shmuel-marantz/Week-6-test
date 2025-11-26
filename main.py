from fastapi import FastAPI, HTTPException, UploadFile
import uvicorn
import sqlite3
import csv
import io

app = FastAPI()

class Soldier:
    def __init__(self, number, first_name, last_name, gender, city, distance):
        self.number = number
        self.first_name = first_name
        self.last_name = last_name
        self.gender = gender
        self.city = city
        self.distance = distance
        self.status = 'On hold'

@app.post("/upload-csv")
def upload_csv(file: UploadFile):
    if file.content_type != "text/csv":
         return {"error": "File must be a CSV"}
    content = file.file.read().decode("utf-8")
    reader = csv.reader(io.StringIO(content))
    header = next(reader)
    rows = list(reader)
    # for line in rows:
    #     print(line)
    x = occupy_rooms(sort_distances(collect_distances(rows)), rows)
    return {
        # "filename": file.filename,
        # "content_type": file.content_type,
        # "total_rows": len(rows),
        # "columns": header,
        # "data": rows[0:5],
        "message": f"Successfully processed CSV with {len(rows)} rows",
        2: x,
        'Assigned:': 160,
        'Remained:': 140,
    }


def insert_table_into_class(tbl):
    soldiers = []
    for sol in range(len(tbl)):
        id = sol + 1
        id = f"s{id}"
        id = Soldier(tbl[sol][0], tbl[sol][1], tbl[sol][2], tbl[sol][3], tbl[sol][4], tbl[sol][5])
        soldiers.append(id)
    return soldiers

def collect_distances(table: list[list]):
    distances = []
    for s in table:
        distances.append(int(s[5]))
    return distances

def sort_distances(distances: list):
    two_dorms = []
    for i in range(16):
        room = []
        for j in range(10):
            max_dis = max(distances)
            room.append(max_dis)
            distances.remove(max_dis)
        two_dorms.append(room)
    return two_dorms

def occupy_rooms(two_dorms,table):
    for i in range(16):
        for j in range(10):
            for s in table:
                if two_dorms[i][j] == s[5]:
                    two_dorms[i][j] = s.copy()
                    table.remove(s)
                    break
    return two_dorms




if __name__ == "__main__":
 uvicorn.run(app, host="localhost", port=8000)