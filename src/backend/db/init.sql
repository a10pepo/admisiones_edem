-- Enums
CREATE TYPE user_role AS ENUM ('CANDIDATE', 'ADMISSIONS', 'MANAGEMENT', 'COORDINATION');
CREATE TYPE program_type AS ENUM ('BACHELOR', 'MASTER');
CREATE TYPE application_status AS ENUM ('RECEIVED', 'UNDER_REVIEW', 'ADMITTED', 'REJECTED');
CREATE TYPE interview_mode AS ENUM ('IN_PERSON', 'ONLINE');
CREATE TYPE interview_status AS ENUM ('SCHEDULED', 'COMPLETED', 'CANCELLED');

-- Tables
CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    entra_oid TEXT NOT NULL UNIQUE,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    phone TEXT NOT NULL,
    role user_role NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    registration_date DATE NOT NULL DEFAULT CURRENT_DATE
);

CREATE TABLE candidates (
    user_id INT PRIMARY KEY REFERENCES users(user_id),
    country_of_residence TEXT NOT NULL,
    previous_studies TEXT NOT NULL,
    average_grade NUMERIC(4,2)
);

CREATE TABLE programs (
    program_id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    type program_type NOT NULL,
    academic_year TEXT NOT NULL,
    total_places INT NOT NULL,
    price NUMERIC(10,2) NOT NULL,
    requires_interview BOOLEAN NOT NULL DEFAULT FALSE,
    is_active BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE applications (
    application_id SERIAL PRIMARY KEY,
    candidate_id INT NOT NULL REFERENCES candidates(user_id),
    program_id INT NOT NULL REFERENCES programs(program_id),
    manager_id INT REFERENCES users(user_id),
    application_date DATE NOT NULL DEFAULT CURRENT_DATE,
    status application_status NOT NULL DEFAULT 'RECEIVED',
    documentation_complete BOOLEAN NOT NULL DEFAULT FALSE,
    notes TEXT
);

CREATE TABLE interviews (
    interview_id SERIAL PRIMARY KEY,
    application_id INT NOT NULL REFERENCES applications(application_id),
    interviewer_id INT REFERENCES users(user_id),
    scheduled_at TIMESTAMP NOT NULL,
    mode interview_mode NOT NULL,
    status interview_status NOT NULL DEFAULT 'SCHEDULED',
    assessment TEXT
);