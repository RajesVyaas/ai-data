-- PostgreSQL: long-running queries
SELECT pid, now() - query_start AS runtime, state, left(query, 120) AS query
FROM pg_stat_activity WHERE state <> 'idle' ORDER BY runtime DESC LIMIT 10;

-- PostgreSQL: largest tables
SELECT relname, pg_size_pretty(pg_total_relation_size(relid)) AS size
FROM pg_catalog.pg_statio_user_tables ORDER BY pg_total_relation_size(relid) DESC LIMIT 10;

-- MySQL: connections and slow queries
SHOW GLOBAL STATUS LIKE 'Threads_connected';
SHOW GLOBAL STATUS LIKE 'Slow_queries';

-- Oracle: tablespace usage
SELECT tablespace_name, ROUND(used_percent,1) AS used_pct FROM dba_tablespace_usage_metrics ORDER BY used_percent DESC;

-- MongoDB (mongosh):
-- db.currentOp({ secs_running: { $gt: 5 } })
-- db.mycollection.stats()
