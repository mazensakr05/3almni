# Incident 01: The Broken Checkout

**Level:** Easy

It is Friday, 18:40. Your team shipped a new release of an online school-supplies shop at 18:00.

A customer just wrote: *"I can't pay!"*

You are the engineer on call. The shop runs on 3 servers: `web-1`, `web-3`, and `web-2`. The release was rolled out to `web-1` and `web-3`. `web-2` has not been updated yet.

You have the request log from 18:00 to 18:40. Find out what is wrong, then report it.

## How to read the log

The first line is the number of log lines `N`. Each of the next `N` lines is:

```
TIME SERVER METHOD PATH STATUS DURATION
18:21:33 web-1 POST /checkout 500 105ms
```

Status codes:

- `2xx` means OK.
- `4xx` means the visitor made a mistake (for example, `404` page not found).
- `5xx` means the server broke. This is our problem.
