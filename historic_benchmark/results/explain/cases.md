**caught laundering (highest score):** score 0.999 (cutoff 0.911), laundering = True
Groups (log-odds): transaction +4.50, sender out +1.38, sender in +3.01, receiver out +0.24, receiver in +1.21
Main reasons: type=ACH = 1 (+2.68); sender_credit_type=ACH_max = 16,975 (+1.19); amount_usd = 16,975 (+0.91)

**false alarm (highest-scored normal):** score 0.995 (cutoff 0.911), laundering = False
Groups (log-odds): transaction +4.10, sender out +1.18, sender in +2.48, receiver out +0.13, receiver in +0.67
Main reasons: type=ACH = 1 (+2.46); sender_credit_type=ACH_max = 18,756 (+1.26); amount_usd = 17,681 (+0.80)

**missed laundering (median score below the cutoff):** score 0.445 (cutoff 0.911), laundering = True
Groups (log-odds): transaction +3.61, sender out -1.69, sender in +1.25, receiver out +0.38, receiver in -0.56
Main reasons: sender_debit_type=Cheque_max = 2,811 (-0.38); sender_debit_type=Cheque_total = 14,915 (-0.27); sender_debit_type=Cheque_count = 9 (-0.22)
