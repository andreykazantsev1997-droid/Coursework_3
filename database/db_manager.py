import psycopg2

class DBManager:
    def __init__(self):
        self.database = 'aviation_db'
        self.user = 'postgres'
        self.password = "stud123"
        self.host = 'localhost'
        self.port = '5432'
        self.conn = psycopg2.connect(database=self.database,
                                     user=self.user,
                                     password=self.password,
                                     host=self.host,
                                     port=self.port)

    def create_tables(self):
        with self.conn.cursor() as cur:
            cur.execute("""CREATE TABLE IF NOT EXISTS countries(
            id SERIAL PRIMARY KEY,
            country_name VARCHAR(30) UNIQUE,
            min_lat FLOAT,
            max_lat FLOAT,
            min_lon FLOAT,
            max_lon FLOAT
            );
            CREATE TABLE IF NOT EXISTS airplanes(
            id SERIAL PRIMARY KEY,
            country_id INT REFERENCES countries(id),
            icao24 VARCHAR(20),
            callsign VARCHAR(20),
            latitude FLOAT,
            longitude FLOAT,
            altitude FLOAT,
            velocity FLOAT);""")
        self.conn.commit()

    def insert_country(self, country_name, coordinates):
        with self.conn.cursor() as cur:
            cur.execute("""INSERT INTO countries(country_name, min_lat, max_lat, min_lon, max_lon) 
            VALUES( %s, %s, %s, %s, %s) ON CONFLICT (country_name) DO NOTHING""",
                        (country_name, coordinates["min_lat"], coordinates["max_lat"],
                         coordinates["min_lon"],coordinates["max_lon"],))
        self.conn.commit()

    def get_countries(self):
        with self.conn.cursor() as cur:
            cur.execute("""SELECT * FROM countries""")
            countries_data = cur.fetchall()
            return countries_data

    def insert_airplane(self, country_id, plane_data):
        with self.conn.cursor() as cur:
            cur.execute("""INSERT INTO airplanes(country_id, icao24, callsign, latitude, longitude, 
            altitude, velocity) VALUES (%s, %s, %s, %s, %s, %s, %s)""",
                        (country_id, plane_data[0], plane_data[1], plane_data[6], plane_data[5], plane_data[7], plane_data[9]))
        self.conn.commit()
