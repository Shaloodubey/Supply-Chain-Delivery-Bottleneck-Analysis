-- ============================================================================
-- Project: Supply Chain & Delivery Operations Bottleneck Analysis
-- ============================================================================

-- SLA Compliance & Peak-Hour Bottlenecks by Hub
SELECT 
    hub_name,
    COUNT(delivery_id) AS total_deliveries,
    ROUND(AVG(delivery_duration_mins), 2) AS avg_delivery_mins,
    ROUND(100.0 * SUM(sla_breach) / COUNT(delivery_id), 2) AS sla_breach_pct
FROM cleaned_delivery_logs
GROUP BY hub_name
ORDER BY sla_breach_pct DESC;
