# Performance Testing Using Apache JMeter

## Introduction to Performance Testing

**What is Performance Testing?**

Performance Testing is a type of software testing used to evaluate an application's speed, responsiveness, stability, scalability and reliability under a particular workload.

It helps determine how an application behaves when multiple users access it or when the system handles different levels of traffic.

### Why Do We Perform Performance Testing?

Performance testing is performed to:

- Evaluate application speed and response time
- Identify performance bottlenecks
- Check application stability under different workloads
- Understand how the application behaves with multiple concurrent users
- Measure system scalability as the workload increases
- Ensure a smooth user experience
- Identify potential failures before an application goes into production

### Importance of Performance Testing

An application may function correctly during functional testing but still perform poorly when many users access it simultaneously.

For example, an e-commerce application might work perfectly for one user but become slow or unresponsive during a major sale when thousands of users access it.

Performance testing helps identify such issues before they affect real users.

## Types of Performance Testing

1. **Load Testing:** Evaluates application performance under expected user loads.
2. **Stress Testing:** Evaluates application behaviour beyond its normal operating capacity to identify its limits.
3. **Spike Testing:** Checks how an application responds to sudden increases or decreases in workload.
4. **Endurance Testing (Soak Testing):** Checks application stability over an extended period under sustained load.
5. **Scalability Testing:** Evaluates how well an application handles increasing workloads as resources or capacity are increased.
6. **Volume Testing:** Evaluates application performance when handling large volumes of data.

## Overview

This project demonstrates performance testing using **Apache JMeter**. Different performance testing scenarios were executed against the JSONPlaceholder Posts API to observe response times, throughput and error rates under different load conditions.

**API tested:** `https://jsonplaceholder.typicode.com/posts`

## Tools and Technologies

- Apache JMeter 5.6.3
- Java OpenJDK 21.0.11
- Visual Studio Code
- JSONPlaceholder API

## Test Scenarios

The following five performance testing scenarios were created and executed:

1. **Basic Load Test:** Evaluates API performance under a basic load
2. **Spike Test:** Observes performance when the number of requests increases sharply
3. **Endurance Test:** Evaluates API stability over an extended period
4. **Gradual Load Test:** Observes performance as the load increases gradually
5. **Breaking Point Test:** Attempts to identify the load at which performance begins to degrade or failures occur

## Test Execution

1. Install Java and Apache JMeter
2. Verify the Java installation using 'java -version'
3. Open Apache JMeter
4. Create a Test Plan and configure the required Thread Groups
5. Add HTTP Request samplers for the JSONPlaceholder Posts API
6. Configure View Results Tree and Summary Report listeners
7. Run each test scenario
8. Save the test results as CSV files for analysis

## Performance Metrics

The following metrics were used to evaluate performance:

- **Average Response Time:** Average time taken to process requests.
- **Minimum Response Time:** Shortest recorded response time.
- **Maximum Response Time:** Longest recorded response time.
- **Standard Deviation:** Variation in response times.
- **Error Percentage:** Percentage of failed requests.
- **Throughput:** Number of requests processed per unit of time.

## Test Results Summary

| Test Scenario | Samples | Avg. Response (ms) | Error Rate |
|---|---:|---:|---:|
| Basic Load | 5 | 490 | 0% |
| Spike | 30 | 487 | 0% |
| Endurance | 2,640 | 223 | 0% |
| Gradual Load | 10 | 591 | 0% |
| Breaking Point | 50 | 447 | 0% |

## Observations

- All five test scenarios completed with a 0% error rate
- The Endurance Test recorded the lowest average response time at 223 ms
- The Gradual Load Test recorded the highest average response time at 591 ms
- The Spike Test recorded a maximum response time of 1,448 ms
- The Breaking Point Test completed all 50 samples without errors. A breaking point was not identified within the tested load

## Project Structure

```
Day 15/
├── Day15_Performance_Testing.jmx
├── Basic_Load_Test_Results.csv
├── Spike_Test_Results.csv
├── Endurance_Test_Results.csv
├── Gradual_Load_Test_Results.csv
├── Breaking_Point_Test_Results.csv
└── README.md
```

## 11. Conclusion

Performance testing was performed using Apache JMeter across five different scenarios. The results were collected and analysed using response time, throughput, standard deviation, and error percentage.

All executed scenarios reported a 0% error rate. These results provide a basic understanding of API performance under the tested conditions.
