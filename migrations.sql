CREATE TABLE IF NOT EXISTS logs (
    ts DateTime,
    project String,
    service String,
    level String,
    message String
) ENGINE = MergeTree()
ORDER BY ts;

CREATE TABLE IF NOT EXISTS profiles (
    ts DateTime,
    project String,
    service String,
    cpu_usage Float64,
    mem_usage Float64
) ENGINE = MergeTree()
ORDER BY ts;

CREATE TABLE IF NOT EXISTS incidents (
    ts DateTime,
    project String,
    service String,
    symptom String,
    cause String
) ENGINE = MergeTree()
ORDER BY ts;

