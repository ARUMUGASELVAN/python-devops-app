# AWS Cloud Monitoring – Troubleshooting Guide

## Scenario 1: High CPU Utilization

**Issue:** EC2 CPU usage reaches 95%.

**Investigation:**
```bash
top
ps -p 2456 -f
```

**Action:** Identify the high CPU process, investigate the cause and take an approved corrective action.

## Scenario 2: High Memory Usage

**Issue:** Server memory usage is high.

**Investigation:**
```bash
free -m
top
```

**Action:** Identify memory-consuming processes and investigate application behaviour.

## Scenario 3: Disk Usage Critical

**Issue:** EC2 disk usage reaches 95%.

**Investigation:**
```bash
df -h
du -sh *
```

**Action:** Identify large files and directories. Clean up only approved unnecessary files.

## Scenario 4: Nginx Service Failure

**Issue:** Website is not accessible.

**Investigation:**
```bash
sudo systemctl status nginx
tail -f /var/log/nginx/error.log
```

**Action:** Investigate the error and restart the service if approved:
```bash
sudo systemctl restart nginx
```

## Scenario 5: CloudWatch Alert

**Issue:** CPU threshold alarm is triggered.

**Investigation:**
- Check CloudWatch CPU metrics.
- Identify the affected EC2 instance.
- Investigate server processes.
- Review application logs.

**Action:** Resolve or escalate the issue and verify recovery.

## Incident Documentation

Record the following details:
1. Issue
2. Investigation
3. Root Cause
4. Action Taken
5. Resolution

## Status
These are documented troubleshooting scenarios for learning and simulation. They have not been executed on a live AWS environment.
