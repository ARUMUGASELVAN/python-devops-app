# CloudWatch Alarm Configuration

## Objective
Monitor EC2 CPU utilization and identify high CPU usage.

## Alarm Settings

| Setting | Configuration |
|---|---|
| Metric | EC2 CPUUtilization |
| Statistic | Average |
| Period | 5 minutes |
| Threshold | Greater than 80% |
| Evaluation Periods | 2 |
| Alarm State | ALARM |
| Notification | Amazon SNS |

## Alarm Workflow

1. EC2 generates CPU utilization metrics.
2. CloudWatch monitors the metrics.
3. If CPU utilization exceeds 80% for the configured evaluation periods, the alarm enters ALARM state.
4. SNS sends an email notification to the subscribed administrator.
5. When CPU returns to normal and satisfies the evaluation criteria, the alarm returns to OK.

## Important Notes

- SNS email subscription must be confirmed.
- EC2 requires appropriate IAM permissions for agent-based metric and log publishing.
- This configuration is a documentation example, not a deployed AWS alarm.

## Status
Documented for simulation and learning purposes.
