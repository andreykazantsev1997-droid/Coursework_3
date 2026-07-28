import psycopg2


class DBManager:
    """Класс для подключения к базе данных PostgreSQL"""

    def __init__(self):
        self.database = "aviation_db"
        self.user = "postgres"
        self.password = "stud123"
        self.host = "localhost"
        self.port = "5432"
        self.conn = psycopg2.connect(
            database=self.database,
            user=self.user,
            password=self.password,
            host=self.host,
            port=self.port,
        )

    def create_tables(self):
        """Создание таблиц countries, airplanes"""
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
        """Добавление страны и её координаты в таблицу countries"""
        with self.conn.cursor() as cur:
            cur.execute(
                """INSERT INTO countries(country_name, min_lat, max_lat, min_lon, max_lon)
            VALUES( %s, %s, %s, %s, %s) ON CONFLICT (country_name) DO NOTHING""",
                (
                    country_name,
                    coordinates["min_lat"],
                    coordinates["max_lat"],
                    coordinates["min_lon"],
                    coordinates["max_lon"],
                ),
            )
        self.conn.commit()

    def get_countries(self):
        """Возвращает список всех стран из базы данных"""
        with self.conn.cursor() as cur:
            cur.execute("""SELECT * FROM countries""")
            countries_data = cur.fetchall()
            return countries_data

    def insert_airplane(self, country_id, plane_data):
        """Сохраняет данные о самолете в таблицу airplanes"""
        with self.conn.cursor() as cur:
            cur.execute(
                """INSERT INTO airplanes(country_id, icao24, callsign, latitude, longitude,
            altitude, velocity) VALUES (%s, %s, %s, %s, %s, %s, %s)""",
                (
                    country_id,
                    plane_data[0],
                    plane_data[1],
                    plane_data[6],
                    plane_data[5],
                    plane_data[7],
                    plane_data[9],
                ),
            )
        self.conn.commit()

    def get_countries_and_aeroplanes_count(self):
        """Возвращает список стран со счетчиком самолетов в их пространстве"""
        with self.conn.cursor() as cur:
            cur.execute("""SELECT countries.country_name, COUNT(airplanes.id)
                        FROM countries
                        LEFT JOIN airplanes ON countries.id = airplanes.country_id
                        GROUP BY countries.country_name""")
            planes_and_country = cur.fetchall()
            return planes_and_country

    def get_all_aeroplanes(self):
        """Возвращает полный список всех сохраненных самолетов"""
        with self.conn.cursor() as cur:
            cur.execute("""SELECT * FROM airplanes""")
            planes_data = cur.fetchall()
            return planes_data

    def get_avg_speed(self):
        """Вычисляет и возвращает среднюю скорость всех самолетов"""
        with self.conn.cursor() as cur:
            cur.execute("""SELECT AVG(velocity) FROM airplanes """)
            velocity = cur.fetchone()
            return velocity[0]

    def get_aeroplanes_with_higher_speed(self):
        """Возвращает список самолетов со скоростью выше средней"""
        with self.conn.cursor() as cur:
            cur.execute(
                """SELECT * FROM airplanes WHERE velocity > (SELECT AVG(velocity) FROM airplanes)"""
            )
            higher_speed = cur.fetchall()
            return higher_speed

    def get_aeroplanes_with_keyword(self, keyword):
        """Ищет и возвращает самолеты по части позывного"""
        with self.conn.cursor() as cur:
            cur.execute(
                """SELECT * FROM airplanes WHERE callsign LIKE %s""", (f"%{keyword}%",)
            )
            planes_keyword = cur.fetchall()
            return planes_keyword
