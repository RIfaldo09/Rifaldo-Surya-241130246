SELECT
  tanggal_proses,
  status,
  risk_category,
  COUNT(*) AS jumlah_order
FROM workspace.rifaldo_241130246_dw.fact_shipments
GROUP BY tanggal_proses, status, risk_category
ORDER BY tanggal_proses, jumlah_order DESC;