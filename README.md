# Kafka Lab — P1 to P9

Short versions based on the supplied lab code. No `config.py` or topic-creation script.

## Setup (Windows PowerShell)

Install the Python package:

```powershell
pip install -r requirements.txt
```

From your Kafka folder (`C:\kafka\kafka_2.13-4.4.0`), initialize storage **only once**:

```powershell
.\bin\windows\kafka-storage.bat random-uuid
# Copy the printed ID into the next command
.\bin\windows\kafka-storage.bat format --standalone -t PASTE_ID_HERE -c .\config\server.properties
```

For P6 on your single-broker setup, add these lines once to `config\server.properties`:

```properties
transaction.state.log.replication.factor=1
transaction.state.log.min.isr=1
```

Start Kafka each lab session (keep this terminal open):

```powershell
$env:KAFKA_HEAP_OPTS="-Xms1G -Xmx1G"
.\bin\windows\kafka-server-start.bat .\config\server.properties
```

Kafka's automatic topic creation must be enabled (it is enabled by default in a standard Kafka configuration). The programs use only these three topics:

- `group-a`: P1, P2, P5, P6 and P7
- `group-b`: P3 and P4 (P4 also performs the alert part of original P10)
- `group-c`: P8 and P9

## Run the programs

Run from the folder containing the Python files:

```powershell
python p1.py
python p2.py
python p3.py
python p4.py
python p5.py
python p6.py
python p7.py
python p8.py
python p9.py
```

P1 sends five messages and then keeps its consumer running. P7 is the alternative manual-commit consumer; use it instead of P1's consumer when demonstrating Program 7. P4 is the combined consumer/alert-producer for original Programs 4 and 10.

## Inputs for P8 and P9

P8 and P9 read keyed input records from `group-c`, then write results back to that same topic with different keys. Open another PowerShell window and use Kafka's console producer with keys enabled.

For P8, start `python p8.py`, then run:

```powershell
.\bin\windows\kafka-console-producer.bat --bootstrap-server localhost:9092 --topic group-c --property parse.key=true --property key.separator=:
```

At the `>` prompt, enter:

```text
word-in:hello kafka hello world
```

For P9, start `python p9.py`, then run the console producer again and enter:

```text
stock-in:{"ticker":"TCS","price":3500}
```

P8 only reads `word-in`; P9 only reads `stock-in`. Their output records are ignored by the input filters, so they do not process their own output.

## Topic pairing

| Topic | Producer | Consumer |
|---|---|---|
| `group-a` | P1, P2, P5, P6 | P1 consumer or P7 |
| `group-b` | P3 | P4 (also publishes alerts) |
| `group-c` | Console input for P8/P9; P8/P9 also publish output | P8 and P9 |

Press `Ctrl+C` to stop a program that is continuously consuming.
