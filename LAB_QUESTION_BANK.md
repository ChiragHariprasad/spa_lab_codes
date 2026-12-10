# Lab Question Bank — Original Programs 1–10

These are concise task statements based on the supplied lab reference.

1. **Simple Producer and Consumer:** Write a Kafka producer that sends five `Hello World` messages and a consumer that reads and prints messages from the topic.
2. **Asynchronous Producer with Callback:** Send messages asynchronously and use a callback to report successful or failed delivery.
3. **IoT Sensor Producer using JSON:** Generate sensor readings containing sensor ID, temperature and humidity; serialize them as JSON and send them to Kafka. Print a high-temperature alert when temperature exceeds 40.
4. **IoT Sensor Consumer using JSON:** Consume sensor JSON messages, deserialize them and print an alert when temperature exceeds 40.
5. **Reliable Kafka Producer using ACKs, Retries and Batching:** Configure `acks='all'`, retries, batch size and linger time; send payment messages and report delivery.
6. **Transactional Kafka Producer:** Send a debit and credit as one transaction; commit on success and abort on failure.
7. **At-least-once Messaging:** Disable automatic offset commits, process each message, then commit its offset synchronously.
8. **Word Count using Kafka:** Consume text, split it into words, maintain running word counts and publish the counts.
9. **Stock Analysis:** Consume stock price JSON and calculate minimum, maximum and average prices over the timestamp-based five-second windows; publish the results.
10. **High Temperature Alerts:** Consume sensor JSON, and when temperature exceeds 40, publish a high-temperature alert.

## How the compact code pack maps to the questions

- `p1.py` implements Program 1.
- `p2.py` implements Program 2.
- `p3.py` implements Program 3.
- `p4.py` combines Programs 4 and 10 to reuse one sensor consumer and one topic.
- `p5.py` implements Program 5.
- `p6.py` implements Program 6.
- `p7.py` implements Program 7.
- `p8.py` implements Program 8.
- `p9.py` implements Program 9.

The question statements are kept separate from the compact implementation files. The original Program 10 remains listed because it is a separate question even though its executable logic is merged into `p4.py`.
