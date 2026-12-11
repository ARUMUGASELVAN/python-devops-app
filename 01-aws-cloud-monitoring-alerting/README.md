# AWS Cloud Monitoring & Alerting

## Project Overview
This project demonstrates an AWS Cloud Monitoring and Alerting workflow for monitoring EC2 server health and identifying infrastructure issues.

## Objective
- Monitor EC2 CPU utilization.
- Understand memory and disk monitoring.
- Configure CloudWatch alarm concepts.
- Understand SNS email notifications.
- Practise Linux troubleshooting commands.

## AWS Services
- Amazon EC2
- Amazon CloudWatch
- CloudWatch Agent
- CloudWatch Alarm
- Amazon SNS
- AWS IAM Role

## Monitoring Configuration

| Metric | Purpose |
|---|---|
| CPU Utilization | Monitor processor usage |
| Memory Utilization | Monitor RAM usage |
| Disk Usage | Monitor storage usage |
| Application Logs | Investigate application errors |

## Alarm Scenario
- Metric: CPU Utilization
- Example threshold: 80%
- Expected action: CloudWatch Alarm
- Notification: Amazon SNS email

## Linux Troubleshooting Commands

```bash
top
free -m
df -h
du -sh *
uptime
tail -f /var/log/nginx/error.log
sudo systemctl status nginx
```

## Troubleshooting Workflow
1. Identify the monitoring alert.
2. Investigate CPU, memory and disk usage.
3. Check application logs.
4. Identify the possible root cause.
5. Take an approved corrective action.
6. Verify service recovery.
7. Document the incident and resolution.

## Project Status
Learning and simulation-based practice. No live AWS deployment has been performed yet.
