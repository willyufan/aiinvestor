"""分开压力模型误报的波动/相关性项；纯描述，不重选模型。"""
from pathlib import Path
import json
import pandas as pd
import numpy as np
R=Path(__file__).resolve().parent
f=pd.read_csv(R/'path8_stress_rows.csv')
d=pd.read_csv(R.parent/'iteration_20270101_01/path8_risk_decomposition.csv')
f=f.merge(d[['candidate_id','trade_date','fixed_weights_future_vol','volatility_variance_delta','correlation_variance_delta','path_and_drift_variance_delta']],on=['candidate_id','trade_date'],how='left',validate='one_to_one')
valid=f[(f.status=='pass')&f.complete_20d].copy()
valid['kind']=np.where(valid.envelope>.26,np.where(valid.realized_20d_vol>.26,'true_positive','false_positive'),np.where(valid.realized_20d_vol>.26,'false_negative','true_negative'))
valid['prediction_variance_error']=valid.envelope**2-valid.fixed_weights_future_vol**2
valid['stress_variance_reconstruction_error']=(valid.base**2+valid.variance_vol_delta+valid.variance_corr_delta-valid.stress**2).abs()
assert valid.stress_variance_reconstruction_error.max()<1e-10
out={}
for sid in valid.candidate_id.unique():
    a=valid[(valid.candidate_id==sid)&valid.disjoint_20d]
    out[sid]={}
    for kind,x in a.groupby('kind'):
        fields=['variance_vol_delta','variance_corr_delta','volatility_variance_delta','correlation_variance_delta','path_and_drift_variance_delta','prediction_variance_error']
        out[sid][kind]={'count':len(x),'mean_variance_components':{k:float(x[k].mean()) for k in fields},'stress_dates':x.historical_stress_end.value_counts().to_dict(),'median_stress_age_calendar_days':float((pd.to_datetime(x.signal_date)-pd.to_datetime(x.historical_stress_end)).dt.days.median()),'base_mae':float((x.base-x.realized_20d_vol).abs().mean()),'envelope_mae':float((x.envelope-x.realized_20d_vol).abs().mean())}
valid.to_csv(R/'path8_error_diagnosis.csv',index=False)
result={'as_of':'2026-12-31','nonoverlap':out,'max_reconciliation_error':float(valid.stress_variance_reconstruction_error.max()),'evaluation_check':'冻结投影估计本来≤25%，以26%做告警时基线召回0是构造属性，不能单靠召回提升宣称预测有效；同时看误报与连续风险MAE。','limits':'固定先波动后相关，顺序敏感；false_positive等为事后诊断标签，未来协方差从不参与历史压力选择。模型事后选择，未独立OOS。'}
(R/'path8_error_diagnosis.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
print(json.dumps(out['wide_corr_25_frozenexec25'],ensure_ascii=False,indent=2))
