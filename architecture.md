# AWS Cloud Monitoring Architecture

## Architecture Flow

```text
              EC2 Instance
                   |
          +--------+--------+
          |                 |
    CPU Metrics       CloudWatch Agent
          |             /         \
          |        RAM / Disk    Application Logs
          |             \         /
          +------- CloudWatch ----+
                     |
               CloudWatch Alarm
                CPU > 80%
                     |
                Amazon SNS
                     |
               Email Alert
```

## Component Responsibilities

| Component | Responsibility |
|---|---|
| EC2 | Hosts the application |
| CloudWatch Metrics | Monitors CPU utilization |
| CloudWatch Agent | Collects additional system metrics and logs |
| CloudWatch Alarm | Detects threshold breaches |
| SNS | Sends email notifications |

## Expected Outcome

The monitoring workflow helps identify high CPU usage, collect server logs, trigger alerts and notify administrators.

## Implementation Status

Architecture documented as a learning simulation. Live AWS deployment is not yet completed.
