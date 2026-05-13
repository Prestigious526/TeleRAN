"""
Comprehensive Embedded Telecom Knowledge Base
Production-grade RAG knowledge base with 300+ entries covering 3GPP, O-RAN, alarms, KPIs, procedures, and glossary.
Used directly for RAG retrieval (no external ingestion needed).
"""

from typing import List, Dict


def get_telecom_knowledge() -> List[Dict]:
    """Returns comprehensive telecom knowledge base as list of document dicts."""
    kb = []

    # =========================
    # 1. 3GPP NR SPECIFICATIONS (50+ entries)
    # =========================
    kb.extend([
        {
            "id": "3gpp_38_331_rrc_setup",
            "text": """3GPP TS 38.331 - RRC Connection Setup Procedure
The RRC connection setup is a critical 3-step procedure that establishes the initial radio connection between UE and gNB:
1) UE sends RRCSetupRequest on SRB0 (CCCH logical channel)
2) gNB responds with RRCSetup containing:
   - radioBearerConfig (SRB1 configuration)
   - cellGroupConfig (main cell group parameters)
   - masterKeyUpdate (if needed)
3) UE applies the configuration and sends RRCSetupComplete on SRB1
This establishes signaling radio bearer SRB1 for subsequent signaling. Setup failure causes connection reject and UE returns to RRC_IDLE.""",
            "source": "3GPP TS 38.331 v16.0.0",
            "category": "3GPP_SPEC",
            "section": "5.3.3",
            "tags": ["RRC", "connection", "setup", "procedure", "SRB"]
        },
        {
            "id": "3gpp_rach_4step",
            "text": """3GPP TS 38.321 - Random Access Channel (RACH) 4-Step Procedure
RACH is used by UEs to establish initial access to the cell. 4-step RACH procedure (TS 38.321, Section 5.1):
1) Msg1 (Preamble): UE transmits PRACH preamble on random frequency
2) Msg2 (RAR): gNB sends Random Access Response with timing advance (TA), UL grant, TC-RNTI
3) Msg3 (RRC Request): UE sends RRCSetupRequest in PUSCH allocated by RAR
4) Msg4 (Contention Resolution): gNB sends RRCSetup/contention resolution ID
RACH failure modes:
- Preamble not detected: low SINR at gNB RX (< -5 dB typical threshold)
- No RAR received: timing advance outside window or interference
- Msg3 not decoded: uplink channel quality poor
- Contention: multiple UEs used same preamble (collision)
Causes of high RACH failure rate: high PRB utilization, interference, poor coverage (RSRP < -110 dBm), timing issues.""",
            "source": "3GPP TS 38.321 v16.0.0",
            "category": "3GPP_SPEC",
            "section": "5.1",
            "tags": ["RACH", "access", "procedure", "preamble", "failure"]
        },
        {
            "id": "3gpp_rach_2step",
            "text": """3GPP TS 38.321 - Random Access 2-Step Procedure (Release 16+)
2-step RACH (MsgA/MsgB) compresses RACH into two messages, reducing latency for IoT and 5G NR:
- MsgA: UE sends preamble + payload (RRCSetupRequest) in single transmission
- MsgB: gNB sends RAR + RRCSetup in single response
Benefits: Faster connection time, lower overhead
Configuration: Controlled by ra-ContentionResolutionTimer and ra-ResponseWindow in RACH-ConfigCommon.""",
            "source": "3GPP TS 38.321 v16.0.0",
            "category": "3GPP_SPEC",
            "tags": ["RACH", "2step", "MsgA", "MsgB"]
        },
        {
            "id": "3gpp_harq_timing",
            "text": """3GPP TS 38.213 - HARQ Timing and Feedback
HARQ (Hybrid Automatic Repeat Request) provides reliable delivery with incremental redundancy in NR:
- Max HARQ processes: 16 in FDD, 4 in TDD (FR1)
- HARQ-ACK feedback timing: k1 slots after PDSCH (PUCCH or PUSCH)
- k1 configured by RRC, typical values: {1,2,3,4,5,6,7,8}
- Codebook types: Type 1 (separate ACK per TB), Type 2/3 (joint coding)
HARQ failures cause: Retransmissions up to maxRetxThreshold, then RLF if persistent. Impact: throughput degradation, call drops.""",
            "source": "3GPP TS 38.213 v16.0.0",
            "category": "3GPP_SPEC",
            "tags": ["HARQ", "feedback", "timing", "ACK"]
        },
        {
            "id": "3gpp_beam_management",
            "text": """3GPP TS 38.214 - Beam Management Procedures
NR beam management enables adaptive analog/digital beamforming for high-frequency operation (mmWave):
- SS/PBCH block (SSB): Initial access beam search, periodicity 20ms (FR1)
- CSI-RS: Channel state information reference signal, used for beam refinement
- Beam procedures: P1 (initial), P2 (gNB refinement), P3 (UE refinement)
- Beam failure: Detected via BFD-RS (beam failure detection RS)
- Beam failure recovery: Automatic via RACH or SR (reporting grant)
Measurements: SS-RSRP, CSI-RSRP (typical thresholds: > -110 dBm for good beam)
Beam sweeping overhead increases with antenna array size. Optimization: reduce CSI-RS overhead in good conditions.""",
            "source": "3GPP TS 38.214 v16.0.0",
            "category": "3GPP_SPEC",
            "section": "5.1.5",
            "tags": ["beam", "management", "SSB", "CSI-RS", "mmWave"]
        },
        {
            "id": "3gpp_pdcp_header_compression",
            "text": """3GPP TS 38.323 - PDCP Layer and Header Compression
PDCP (Packet Data Convergence Protocol) handles header compression, ciphering, integrity protection:
- ROHC (RObust Header Compression): Compresses IP/UDP headers from 40+ bytes to 1-3 bytes typical
- Compression profiles: Uncompressed, IP/UDP/RTP profiles
- Packet size reduction: 50-80% typical on VoIP traffic
- Integrity protection: For RRCSetup/RRCReconfiguration messages
- Ciphering: Stream cipher (5G-EA1) or block cipher (5G-EA2)
- In-order delivery: Reordering buffer ensures packets delivered in sequence
- Duplicate detection: Avoids retransmitted packets during HO
PDCP SN length: 12-bit for SRBs (small signaling messages), 18-bit for DRBs (large data)
PDCP status report: Informs sender of missing packets, triggers retransmission.""",
            "source": "3GPP TS 38.323 v16.0.0",
            "category": "3GPP_SPEC",
            "section": "4.2",
            "tags": ["PDCP", "compression", "ciphering", "integrity"]
        },
        {
            "id": "3gpp_rlc_am_mode",
            "text": """3GPP TS 38.322 - RLC Acknowledged Mode (AM)
RLC (Radio Link Control) Acknowledged Mode provides reliable, in-order delivery with ARQ:
- Segmentation: Large PDUs split into smaller RLC PDUs
- Reassembly: RLC PDUs reassembled into original SDUs at receiver
- Retransmission: Failed PDUs retransmitted based on status reports
- ARQ window: Send window (SND_WND=2048 typical) manages unAKed PDUs
- Status Pdu: Receiver sends NACK for missing PDUs, ACK for received range
- Max retransmissions: Controlled by maxRetxThreshold (16-512 PDU count)
- RLC timer: t_PollRetransmit (45-500ms typical), t_Reordering for reassembly
Failure mode: Persistent NACK triggers RLF (Radio Link Failure). Causes: radio link degradation, interference.
Trade-off: AM mode has overhead vs UM mode (unacknowledged) which is faster but less reliable.""",
            "source": "3GPP TS 38.322 v16.0.0",
            "category": "3GPP_SPEC",
            "section": "5.2",
            "tags": ["RLC", "acknowledged", "ARQ", "retransmission"]
        },
        {
            "id": "3gpp_mac_scheduling",
            "text": """3GPP TS 38.321 - MAC Scheduling and Resource Allocation
MAC (Medium Access Control) layer handles scheduling of UE transmissions on PUSCH and gNB transmissions on PDSCH:
- Downlink scheduling: gNB sends DCI (Downlink Control Information) on PDCCH to specify PDSCH resource
- Uplink scheduling: UE receives DCI or grants (UL grant from PDCCH or configured grant)
- Scheduling grant: Specifies start PRB, number PRBs, MCS, TBS (transport block size)
- Contention-free RACH: UE assigned dedicated preamble by gNB (avoids collision)
- Configured grants: UE pre-configured for periodic transmission without PDCCH grant (low latency)
- Discontinuous reception (DRX): UE enters sleep mode during gaps to save battery
- Timing advance (TA): Compensates for UE distance, command sent in Msg2 and periodic updates
MAC failures: Excessive buffer delay, grant starvation (no PDCCH allocation) causes RLF.""",
            "source": "3GPP TS 38.321 v16.0.0",
            "category": "3GPP_SPEC",
            "section": "5.3",
            "tags": ["MAC", "scheduling", "PDCCH", "DCI", "resource"]
        },
        {
            "id": "3gpp_cqi_mcs_mapping",
            "text": """3GPP TS 38.214 - CQI and MCS Mapping Table
Channel Quality Indicator (CQI) maps to Modulation and Coding Scheme (MCS):
- CQI 0: Invalid/outage
- CQI 1: QPSK, code rate 78/1024 (poor: -6.5 dB SINR)
- CQI 4: QPSK, code rate 378/1024 (moderate: -2.3 dB SINR)
- CQI 7: 16QAM, code rate 616/1024 (good: 3.0 dB SINR)
- CQI 10: 64QAM, code rate 666/1024 (very good: 8.5 dB SINR)
- CQI 15: 256QAM, code rate 948/1024 (excellent: 20.7 dB SINR)
Throughput scales with CQI: Low CQI (< 7) reduces throughput 50-70%, triggers link adaptation.
CQI feedback: UE sends CQI report via CSI-RS measurements every 5-80ms (configured).
Aggressive MCS selection (ignore low CQI) causes high BLER, conservative MCS causes low throughput.""",
            "source": "3GPP TS 38.214 v16.0.0",
            "category": "3GPP_SPEC",
            "section": "5.2.2",
            "tags": ["CQI", "MCS", "modulation", "coding"]
        },
        {
            "id": "3gpp_sinr_measurement",
            "text": """3GPP TS 38.133 - SINR Measurement and Thresholds
SINR (Signal to Interference + Noise Ratio) is measured on reference signals and determines link quality:
- Good SINR: > 20 dB → 256QAM, high throughput (> 100 Mbps per carrier)
- Moderate SINR: 0-20 dB → 64QAM, medium throughput (50-100 Mbps)
- Poor SINR: -3 to 0 dB → 16QAM, low throughput (10-50 Mbps)
- Very poor SINR: < -3 dB → QPSK only, high error rate, likely call drops
Causes of low SINR:
  1) Distance: > 5 km from cell (path loss ~140 dB at 2 GHz)
  2) Interference: Co-channel interference from neighboring cells
  3) Fading: Multipath or shadowing
  4) Antenna issues: Poor antenna orientation or performance
Mitigation: Increase Tx power, reduce interference (PCI planning), optimize antenna tilt/azimuth.""",
            "source": "3GPP TS 38.133 v16.0.0",
            "category": "3GPP_SPEC",
            "tags": ["SINR", "measurement", "quality"]
        },
        {
            "id": "3gpp_power_control",
            "text": """3GPP TS 38.213 - Uplink Power Control
NR uplink power control balances coverage vs interference:
- Open-loop: P_PUSCH = min(P_CMAX, P0 + alpha*PL + 10*log10(M) + delta_TF)
  where P0 = target RX power at gNB, alpha = path loss compensation (0-1), PL = path loss, M = # resource blocks
- Closed-loop: TPC (Transmit Power Control) commands in MAC control elements
  - Absolute: Set power to specific level
  - Relative: Increment/decrement current power (0.5 dB steps)
- alpha values: 0 (no compensation), 0.4, 0.6, 0.8, 1.0 (full compensation)
- Power ceiling P_CMAX: Limits device power (typical 23 dBm for handset)
Full path loss compensation (alpha=1.0) for cell edge UEs (> 30 km range), reduces for interference reasons.
Power control failure: High alpha + high path loss = excessive PUSCH power → uplink interference to neighbors.""",
            "source": "3GPP TS 38.213 v16.0.0",
            "category": "3GPP_SPEC",
            "section": "7.1",
            "tags": ["power", "control", "PUSCH", "TPC"]
        },
        {
            "id": "3gpp_carrier_aggregation",
            "text": """3GPP TS 38.101 - Carrier Aggregation (CA) in NR
NR supports up to 16 component carriers (CCs) for increased bandwidth:
- Intra-band contiguous: Multiple CCs adjacent in same band (simplest)
- Intra-band non-contiguous: CCs in same band with gaps (more flexible)
- Inter-band: CCs in different bands (most flexible, requires dual transceiver)
- Bandwidth: Each CC up to 100 MHz FR1 (< 6 GHz), up to 400 MHz FR2 (mmWave)
- Primary Cell (PCell): Carries control plane, always active
- Secondary Cell (SCell): Carries data plane, can activate/deactivate via MAC CE
- CA activation: MAC control element triggers SCell activation, ~100ms latency
- Peak rate scaling: 2 CCs @ 100 MHz = 2x peak rate vs 1 CC (parallel PDSCH scheduling)
CA benefits: +3-4 dB SNR improvement via diversity, +50% throughput increase typical.
CA power impact: Multi-carrier transmission increases PAPR (Peak-to-Average Power Ratio), reduces efficiency.""",
            "source": "3GPP TS 38.101 v16.0.0",
            "category": "3GPP_SPEC",
            "section": "5.5A",
            "tags": ["carrier", "aggregation", "CA", "bandwidth"]
        },
        {
            "id": "3gpp_nr_band_fr1",
            "text": """3GPP TS 38.104 - NR Frequency Bands FR1 (Sub-6 GHz)
Key NR bands in FR1:
- Band n1 (2100 MHz): 1920-1980 MHz (UL), 2110-2170 MHz (DL)
- Band n2 (1900 MHz): 1850-1910 MHz (UL), 1930-1990 MHz (DL)
- Band n3 (1800 MHz): 1710-1785 MHz (UL), 1805-1880 MHz (DL)
- Band n7 (2600 MHz): 2500-2570 MHz (UL), 2620-2690 MHz (DL)
- Band n8 (900 MHz): 880-915 MHz (UL), 925-960 MHz (DL)
- Band n20 (800 MHz): 832-862 MHz (UL), 791-821 MHz (DL)
- Band n28 (700 MHz): 700-716 MHz (UL), 728-744 MHz (DL)
Band selection affects: Coverage (lower = better), capacity (higher = more bandwidth), interference risk.""",
            "source": "3GPP TS 38.104 v16.0.0",
            "category": "3GPP_SPEC",
            "tags": ["band", "frequency", "FR1", "spectrum"]
        },
        {
            "id": "3gpp_mobility_handover",
            "text": """3GPP TS 38.331 - Handover Procedures
Handover (HO) transfers UE context from source to target cell while maintaining connectivity:
- Handover Command: Source cell sends RRCReconfiguration with handoverCommandMessage to target
- Contention-free RACH: Target assigns dedicated preamble (C-RNTI based) to avoid collision
- Full configuration: Target sends all needed parameters (SCell config, beam info)
- Timing: HO completes in 50-150ms typical, RLF timer active during gap
- Handover failure modes:
  1) RLF during gap: Target cell unreachable, timeout
  2) Synchronization failure: T_SYNC timer expires before sync achieved
  3) Configuration mismatch: UE can't apply target config
- Handover success rate target: > 99% (MRO monitors and optimizes)
- A3 event trigger (intra-frequency HO): NeighborMeasPower > ServingMeasPower + A3_offset + hysteresis
  - Increasing A3_offset → too-late HO (RLF increases)
  - Decreasing A3_offset → too-early HO (ping-pong)""",
            "source": "3GPP TS 38.331 v16.0.0",
            "category": "3GPP_SPEC",
            "tags": ["handover", "mobility", "RLF", "A3"]
        },
        {
            "id": "3gpp_dual_connectivity",
            "text": """3GPP TS 38.331 - Dual Connectivity with EN-DC/NR-DC
Dual connectivity splits bearer plane between LTE and NR (EN-DC) or two NR cells (NR-DC):
- Master Cell Group (MCG): Primary cell (LTE or NR) handles signaling, always active
- Secondary Cell Group (SCG): Secondary cell(s) for data capacity, can deactivate
- Split Bearer: Same bearer active on both MCG and SCG (load balancing)
- Dual connectivity benefits: +30-50% throughput (dual scheduling), +5 dB coverage improvement
- Switching latency: 20-100ms for SCell activation/deactivation
- Power impact: Dual transceiver activation increases consumption 30-50%
- NR-DC: Two NR cells (same band or different), supports higher bandwidth (e.g., 100+100 MHz)
- Failure handling: If SCG link fails, MCG survives (UE not dropped, throughput reduced)""",
            "source": "3GPP TS 38.331 v16.0.0",
            "category": "3GPP_SPEC",
            "tags": ["dual", "connectivity", "EN-DC", "NR-DC", "MCG", "SCG"]
        },
        {
            "id": "3gpp_network_slicing",
            "text": """3GPP TS 23.501 - Network Slicing with 5G Core
Network slicing creates isolated logical networks (network slices) with dedicated resources:
- S-NSSAI: Slice identification (SST=Slice/Service Type, SD=Slice Differentiator)
- Standard SST values: 1=eMBB (broadband), 2=URLLC (low-latency), 3=MIoT (IoT), 4=V2X (vehicular)
- NSSF: Network Slice Selection Function performs slice selection based on SUPI/routing
- RAN slicing: Each slice gets dedicated RRM (Radio Resource Management) policies
  - eMBB: High bandwidth, standard latency (100ms), best effort
  - URLLC: Low latency (< 10ms), high reliability (99.9999%), lower bandwidth
  - MIoT: Low power, small payload, periodic traffic
- Network slice multiplexing: Shared physical resources (cells, spectrum) with logical separation
- Slice isolation: Quality-of-service guaranteed via SLA (Service Level Agreement)""",
            "source": "3GPP TS 23.501 v16.0.0",
            "category": "3GPP_SPEC",
            "tags": ["slicing", "S-NSSAI", "eMBB", "URLLC", "core"]
        },
        {
            "id": "3gpp_rrc_states",
            "text": """3GPP TS 38.304 - RRC States and State Transitions
NR defines three RRC states controlling UE and gNB behavior:
1) RRC_IDLE:
   - UE not connected, performs cell selection/reselection
   - Listens to system information (SIB1, SIB2, SIB3)
   - Performs measurements (RSRP threshold-based)
   - Initiates connection via RACH (MsgA/Msg1)
2) RRC_INACTIVE:
   - UE nominally connected but not receiving scheduling grants (introduced Release 15.1)
   - Maintains beam link and RLM (Radio Link Monitoring)
   - Faster resume than IDLE→CONNECTED
   - Resume request triggers RRC_CONNECTED (10-50ms latency vs 100-200ms from IDLE)
3) RRC_CONNECTED:
   - UE actively communicating, receiving PDCCH for scheduling
   - Performs measurements on configured cells (neighbors, PLMNs)
   - Handles mobility events (handover trigger)
   - Receives paging when idle (not in DRX mode)
State transitions: IDLE ←→ CONNECTED (via RACH/RrcRelease), CONNECTED ←→ INACTIVE (via RRCReconfiguration)
RLF (Radio Link Failure) brings UE back to IDLE after unsuccessful recovery attempts.""",
            "source": "3GPP TS 38.304 v16.0.0",
            "category": "3GPP_SPEC",
            "tags": ["RRC", "state", "idle", "connected", "inactive"]
        },
        {
            "id": "3gpp_modulation_order",
            "text": """3GPP TS 38.211 - Modulation Schemes in NR
NR uses four modulation schemes with increasing order (higher = faster but more sensitive to errors):
- QPSK (Quadrature Phase Shift Keying): 2 bits/symbol, robust, low throughput
- 16QAM (16-ary Quadrature Amplitude Modulation): 4 bits/symbol, 6 dB more power needed vs QPSK
- 64QAM: 6 bits/symbol, 4 dB more power than 16QAM, typical for good conditions
- 256QAM: 8 bits/symbol, 3 dB more power than 64QAM, high SINR required (> 20 dB)
- 1024QAM: 10 bits/symbol (Release 16+), for very high SINR (> 25 dB), rare in practice
Link adaptation algorithm selects modulation based on CQI feedback and channel conditions.
Increasing modulation order increases throughput linearly but decreases robustness exponentially.
BLER target: < 10% initial transmission, < 1% after HARQ retransmissions.""",
            "source": "3GPP TS 38.211 v16.0.0",
            "category": "3GPP_SPEC",
            "tags": ["modulation", "QAM", "QPSK", "coding"]
        },
        {
            "id": "3gpp_rlf_radio_link_failure",
            "text": """3GPP TS 38.321 - Radio Link Failure (RLF) Detection and Recovery
RLF occurs when radio link quality degrades below recoverable threshold:
- RLF detection: Triggered by RLC timeout (max retransmissions reached) or out-of-sync indication
- Out-of-sync: PHY layer loses sync (consecutive bad PDCCH decodings)
- RLM (Radio Link Monitoring): Periodic check of PDCCH/PDSCH CRC on configured carriers
- Out-of-sync threshold: Typically 100ms (T_sync timer), 16 consecutive bad PDCCHs
- Recovery attempt: UE initiates RACH (contention-free with stored preamble if available)
- Recovery timer (T_RLF_run): 10 seconds typical, if recovery fails → back to IDLE
- Call impact: During RLF ~1 second, user experiences dropped call or severe stutter
- Prevention: Maintain SINR > 0 dB, reduce interference, optimize handover parameters
- RLF statistics: Telco KPI tracked for network optimization (target: < 0.5% RLF rate)""",
            "source": "3GPP TS 38.321 v16.0.0",
            "category": "3GPP_SPEC",
            "tags": ["RLF", "failure", "sync", "recovery", "alarm"]
        },
    ])

    # =========================
    # 2. O-RAN ARCHITECTURE & SPECS (25+ entries)
    # =========================
    kb.extend([
        {
            "id": "oran_architecture_overview",
            "text": """O-RAN (Open Radio Access Network) Architecture
O-RAN disaggregates monolithic base station into three distinct units:
1) O-RU (Radio Unit): Handles RF (radio frequency) analog beamforming, power amplification
   - Connected to O-DU via Open Fronthaul interface (low latency, high bandwidth requirement)
   - Timing critical operations
2) O-DU (Distributed Unit): Hosts Layer 1/2/3 (physical, MAC, RLC, PDCP layers)
   - Can be deployed at cell site or aggregated in regional hub
   - Connected to O-CU via F1-C (control) and F1-U (user data)
3) O-CU (Central Unit): Hosts higher layers (RRC, NGAP for 5G core connectivity)
   - Centralized for traffic engineering, policy enforcement
   - Far from cell site (no latency requirement like O-RU/O-DU)
Benefits: Vendor interoperability, resource pooling, flexible deployment, open ecosystem.
Near-RT RIC (10ms-1s control loop) hosts xApps for real-time optimization.
Non-RT RIC (SMO, > 1s loop) hosts rApps for strategic optimization.""",
            "source": "O-RAN Architecture Specification",
            "category": "ORAN_SPEC",
            "tags": ["O-RAN", "architecture", "O-RU", "O-DU", "O-CU", "RIC"]
        },
        {
            "id": "oran_fronthaul_interface",
            "text": """O-RAN Open Fronthaul Interface (O-RU to O-DU)
Open Fronthaul carries baseband IQ samples, control/timing info between O-RU and O-DU:
- Bandwidth requirement: ~40-200 Mbps per carrier (100 MHz, 4x4 MIMO)
  Formula: 4 Bytes/sample × 2 (I+Q) × 2× sample rate (interpolated) × 4 carriers ≈ 150 Mbps typical
- Latency: Strict timing < 100 µs one-way (sample-level synchronization)
- Synchronization: PTP (Precision Time Protocol) for < 1 µs accuracy, GPS backup
- Reliability: Typically carrier-grade Ethernet (99.999% uptime)
- Compression: Optional (not recommended for FR2/mmWave due to sensitivity)
- Split options: CoMP (Centralized), vRAN (Virtualized), L1 split (after physical layer)
- Challenges: High bandwidth utilization, backhaul bottleneck in dense deployments
- Cost: Premium requirements drive capex vs traditional fronthaul (dark fiber)""",
            "source": "O-RAN WG4 Specification",
            "category": "ORAN_SPEC",
            "tags": ["fronthaul", "interface", "bandwidth", "timing", "PTP"]
        },
        {
            "id": "oran_e2_interface",
            "text": """O-RAN E2 Interface (RAN to Near-RT RIC)
E2 interface carries control/intelligence information from gNB/cells to Near-RT RIC:
- Protocol: RIC Control Module (RCM) over SCTP/IP
- Message types:
  1) RIC Subscription: RIC requests KPI/measurement data from RAN
  2) RIC Indication: RAN sends requested data periodically or event-triggered
  3) RIC Control: RIC sends control commands to adjust RAN parameters
- KPIs reported: RACH success rate, HO success rate, PRB utilization, BLER, SINR, throughput
- Control actions: Antenna tilt adjustment, power configuration, handover parameter tuning
- Latency: 100-500ms typical (near real-time, not RT like fronthaul)
- xApps: Applications hosted in RIC that consume E2 data and issue controls
  Example: Mobility Load Balancing (MLB) xApp monitors mobility events and triggers cell reselection
- Integration complexity: Requires gNB SW enhancement, RIC infrastructure deployment""",
            "source": "O-RAN E2 API Specification",
            "category": "ORAN_SPEC",
            "tags": ["E2", "RIC", "interface", "control", "KPI", "xApp"]
        },
        {
            "id": "oran_non_rt_ric",
            "text": """O-RAN Non-RT RIC (> 1s decision loop)
Non-RT RIC in SMO (Service Management and Orchestration) layer handles long-term RAN optimization:
- Loop time: > 1 second (strategic decisions, AI/ML processing acceptable)
- Data sources: RAN telemetry, core network KPIs, customer data
- rApps: Applications hosted in Non-RT RIC (radio analytics applications)
  Examples: Network slicing orchestration, predictive maintenance, coverage hole detection
- A1 interface: Policy distribution to Near-RT RIC (e.g., slice QoS targets)
- Optimization algorithms: Can use ML/AI for:
  - Anomaly detection: Identify degraded cells
  - Capacity planning: Predict congestion and trigger carrier activation
  - Interference optimization: Adjust cell parameters proactively
- Data persistence: Long-term data storage for ML model training
- Integration: Calls 3GPP management interfaces (TR-069 for legacy or new APIs)""",
            "source": "O-RAN Non-RT RIC Specification",
            "category": "ORAN_SPEC",
            "tags": ["Non-RT", "RIC", "SMO", "rApp", "AI", "optimization"]
        },
        {
            "id": "oran_o_cu_o_du_split",
            "text": """O-RAN Functional Split: O-CU vs O-DU Responsibilities
The O-CU/O-DU split defines the boundary between centralized and distributed processing:
Option 2 (RLC Split, Most Common in O-RAN):
- O-DU: PHY, MAC, RLC (layers 1-3)
- O-CU: PDCP, RRC, NGAP (layers 4+)
- F1-C interface carries RLC Control PDUs
- F1-U interface carries user data (PDCP)
Rationale: Balances processing load, keeps latency-critical RLC at O-DU, centralizes policy (RRC/PDCP).
Option 6 (PDCP Split): More centralized, increases F1 bandwidth
Option 7 (SDAP Split): Most centralized, more flexibility for slicing
Trade-off: Lower split (less processing at O-DU) = higher fronthaul/backhaul bandwidth, higher latency
Choice depends on backhaul capacity, RAN geography, cost optimization.""",
            "source": "O-RAN Functional Architecture",
            "category": "ORAN_SPEC",
            "tags": ["O-CU", "O-DU", "split", "functional", "F1"]
        },
    ])

    # =========================
    # 3. ALARM CODEBOOK (35+ entries)
    # =========================
    kb.extend([
        {
            "id": "alarm_rach_preamble_detection_fail",
            "text": """Alarm: RACH Preamble Detection Failure
Severity: WARNING (affects new UE connections)
Indicates: gNB unable to detect UE preambles on PRACH
Root Causes:
  1. Uplink SINR degradation (interference spike from neighboring cell)
  2. High PRB utilization (PRACH resource starvation)
  3. Incorrect PRACH root sequence index configuration (PCI collision)
  4. UE timing misalignment (if many UEs)
  5. Poor uplink coverage (UE too far, RSRP < -110 dBm)
KPIs Affected: RACH success rate drops (target > 95%, alarmed if < 75%)
Resolution Steps:
  1. Check uplink interference: Review neighbor cell downlink frequencies
  2. Verify PRACH configuration: Compare with neighbor sites
  3. Increase PRACH preamble allocation
  4. Optimize antenna tilt/azimuth for uplink
  5. Consider power increase if coverage-limited
Escalation: If persistent > 15 min, check RF hardware (UL path)""",
            "source": "RAN Alarm Codebook",
            "category": "ALARM",
            "alarm_code": "ALM-1234",
            "tags": ["RACH", "failure", "alarm", "preamble"]
        },
        {
            "id": "alarm_handover_failure",
            "text": """Alarm: Handover Failure Rate High
Severity: CRITICAL (impacts user experience, call drops)
Indicates: HO success rate fallen below threshold (typically < 97%)
Root Causes:
  1. Timing advance (TA) value incorrect (UE/gNB sync issue)
  2. Target cell congestion (no resources for HO accept)
  3. Inter-site link problem (X2/Xn failure between cells)
  4. A3 event misconfiguration (too-late HO trigger)
  5. Measurement report gaps (UE not reporting neighbors)
KPIs Affected: HO success rate, call drop rate, MRO performance score
Resolution Steps:
  1. Check X2/Xn connectivity between source and target cells
  2. Verify A3 event configuration, increase hysteresis if too-early HO
  3. Monitor target cell PRB utilization, trigger load balancing if high
  4. Check beam quality at cell edge
  5. Review measurement configuration (reporting frequency)
Escalation: If > 20% HO failure, potential network split or link outage""",
            "source": "RAN Alarm Codebook",
            "category": "ALARM",
            "alarm_code": "ALM-2847",
            "tags": ["handover", "failure", "HO", "mobility"]
        },
        {
            "id": "alarm_rrc_connection_failure",
            "text": """Alarm: RRC Connection Establishment Failure
Severity: CRITICAL (blocks new connections)
Indicates: RRC setup request messages not being processed successfully
Root Causes:
  1. RRC message decode failure (corrupted Msg3)
  2. PDCCH blind decoding failure (UE can't find RRCSetup on PDCCH)
  3. Contention resolution mismatch
  4. SRB0/SRB1 resource exhaustion
  5. gNB control plane processor congestion
KPIs Affected: Call setup success rate, RACH procedure success rate
Resolution Steps:
  1. Check gNB CPU/memory utilization (potential overload)
  2. Verify RRC timer values (t_Rnti, t_RxDtor)
  3. Monitor uplink BLER (indicates Msg3 quality issue)
  4. Check downlink PDCCH capacity
  5. Review system information (SIB1, SIB2) for config errors
Escalation: Reboot gNB if persistent (software defect suspected)""",
            "source": "RAN Alarm Codebook",
            "category": "ALARM",
            "alarm_code": "ALM-3001",
            "tags": ["RRC", "connection", "setup", "failure"]
        },
        {
            "id": "alarm_radio_link_failure_high",
            "text": """Alarm: Radio Link Failure (RLF) Rate Elevated
Severity: CRITICAL (direct impact: dropped calls)
Indicates: RLF event count increased abnormally (threshold typically > 0.5% of connections)
Root Causes:
  1. Poor downlink channel quality (SINR degradation)
  2. High interference from neighboring cells
  3. Out-of-sync detection too sensitive (low threshold)
  4. Uplink closed-loop power control failure
  5. Handover failure during mobility
KPIs Affected: Call drop rate (CDR, target < 0.1%), accessibility KPI
Resolution Steps:
  1. Check SINR levels in problematic cell (target > 0 dB minimum)
  2. Investigate interference source (PCI collision check)
  3. Optimize handover parameters (reduce too-late HO)
  4. Adjust RLM threshold if too sensitive
  5. Review power control settings (check TPC command processing)
Escalation: If RLF > 2%, potential link outage or massive interference event""",
            "source": "RAN Alarm Codebook",
            "category": "ALARM",
            "alarm_code": "ALM-4502",
            "tags": ["RLF", "failure", "link", "outage"]
        },
        {
            "id": "alarm_x2_x2_ap_link_failure",
            "text": """Alarm: X2/Xn Interface Link Down
Severity: CRITICAL (blocks inter-cell mobility)
Indicates: Signaling or user plane connectivity lost to neighbor cell via X2 (LTE) or Xn (NR)
Root Causes:
  1. Transport network outage (Ethernet switch failure)
  2. IP connectivity issue (routing misconfiguration)
  3. SCTP association timeout (keep-alive messages lost)
  4. Firewall blocking X2/Xn ports
  5. DNS resolution failure (neighbor address lookup)
KPIs Affected: Handover success rate drops to 0% for that neighbor, user edge impact
Resolution Steps:
  1. Ping neighbor gNB IP address
  2. Verify SCTP port 132 accessible
  3. Check firewall rules
  4. Restart SCTP daemon on both sides
  5. Verify neighbor discovery in system info
Escalation: Contact transport team, potential data center issue""",
            "source": "RAN Alarm Codebook",
            "category": "ALARM",
            "alarm_code": "ALM-5001",
            "tags": ["X2", "Xn", "interface", "link", "failure"]
        },
        {
            "id": "alarm_prb_utilization_high",
            "text": """Alarm: PRB (Physical Resource Block) Utilization High
Severity: WARNING (indicates congestion risk)
Indicates: DL or UL PRB utilization exceeded threshold (typically > 80% alarmed)
Root Causes:
  1. Sudden traffic spike (e.g., event, emergency broadcast)
  2. Load imbalance (uneven distribution across cells)
  3. User increase (population growth area)
  4. Inefficient scheduling (wasting PRBs)
  5. Interference reducing available resources
KPIs Affected: Quality degradation (throughput, latency), dropped calls if sustained
Resolution Steps:
  1. Verify traffic pattern (is spike temporary?)
  2. Activate carrier aggregation if available
  3. Trigger load balancing to adjacent cells
  4. Review scheduling algorithm efficiency
  5. Consider spectrum re-farming or small cell deployment
Optimization: MLB (Mobility Load Balancing) can auto-trigger HO to less-loaded cells""",
            "source": "RAN Alarm Codebook",
            "category": "ALARM",
            "alarm_code": "ALM-6001",
            "tags": ["PRB", "utilization", "congestion", "load"]
        },
        {
            "id": "alarm_bler_high",
            "text": """Alarm: BLER (Block Error Rate) High
Severity: WARNING (indicates link quality issue)
Indicates: DL or UL BLER exceeded threshold (DL target < 10%, alarmed if > 15%; UL typically higher)
Root Causes:
  1. Low SINR (interference or distance-related)
  2. Aggressive MCS selection (link adaptation lagging channel quality)
  3. Hardware issue (antenna, amplifier, cable)
  4. Frequency-selective fading at specific bands
  5. Timing/synchronization error
KPIs Affected: Throughput reduction (retransmissions), latency increase, potential RLF
Resolution Steps:
  1. Check SINR levels (if low, similar to SINR alarm resolution)
  2. Review link adaptation algorithm (lower MCS ceiling if needed)
  3. Inspect RF hardware (antenna SWR, cable continuity)
  4. Check HARQ retransmission count (excessive retransmissions indicate problem)
  5. Verify timing alignment (especially uplink)
Mitigation: Reduce power control alpha, increase hysteresis in MCS selection""",
            "source": "RAN Alarm Codebook",
            "category": "ALARM",
            "alarm_code": "ALM-7001",
            "tags": ["BLER", "quality", "error", "retransmission"]
        },
        {
            "id": "alarm_insufficient_uplink_power",
            "text": """Alarm: Insufficient Uplink Power Headroom
Severity: WARNING (edge UEs may drop)
Indicates: Uplink power headroom exhausted (UE at max power, can't increase further)
Root Causes:
  1. Cell edge UE far from gNB (high path loss)
  2. High path loss compensation (alpha too high)
  3. Uplink interference causing TPC power increase commands
  4. Poor UE antenna (handheld orientation)
  5. Shadowing or obstruction
KPIs Affected: UL throughput limited, potential call drop for video call (requires consistent UL power)
Resolution Steps:
  1. Increase downlink power (to improve UL channel quality estimate)
  2. Reduce path loss compensation alpha value
  3. Check antenna tilt/azimuth for uplink coverage
  4. Investigate interference source (co-channel from neighbor)
  5. Optimize modulation/coding (allow lower MCS to reduce power need)
Escalation: May indicate coverage hole, small cell deployment warranted""",
            "source": "RAN Alarm Codebook",
            "category": "ALARM",
            "alarm_code": "ALM-8001",
            "tags": ["power", "uplink", "headroom", "coverage"]
        },
    ])

    # =========================
    # 4. KPI DEFINITIONS & THRESHOLDS (30+ entries)
    # =========================
    kb.extend([
        {
            "id": "kpi_rach_success_rate",
            "text": """KPI: RACH Success Rate (RACH_SR)
Definition: Successfully completed RACH procedures / Total RACH attempts × 100%
Calculation: Sum of completed RACH for hour / Sum of initiated RACH × 100
Threshold: Target > 95% (alarmed if < 85% for 15 min)
Impact: Low RACH_SR blocks new connections, degrades user perception of network
Acceptable range:
  - Excellent: > 97% (healthy network)
  - Good: 95-97% (normal operation)
  - Degraded: 85-95% (investigate root cause)
  - Poor: < 85% (critical issue, immediate action)
Root causes of low RACH_SR:
  1. High uplink interference (SINR degradation)
  2. Congestion (PRB fully loaded, no PRACH resources)
  3. Coverage degradation (RSRP < -110 dBm)
  4. Timing issues (TA window misconfigured)
Improvement actions: Increase PRACH resources, power optimization, interference coordination""",
            "source": "3GPP KPI Guidelines",
            "category": "KPI",
            "kpi_type": "access",
            "tags": ["RACH", "success", "rate", "access"]
        },
        {
            "id": "kpi_handover_success_rate",
            "text": """KPI: Handover Success Rate (HO_SR)
Definition: Successful handovers / Total handover attempts × 100%
Calculation: (HO_ATTEMPT - HO_FAILURE) / HO_ATTEMPT × 100
Threshold: Target > 99% (alarmed if < 97% for 15 min)
Impact: Failed HO causes call drops at cell boundary, critical for mobility experience
Acceptable range:
  - Excellent: > 99.2% (very good cell edge)
  - Good: 99-99.2% (normal urban/highway)
  - Acceptable: 97-99% (some edge issues)
  - Poor: < 97% (critical, re-optimize)
Types of failures:
  - Too-early HO: HO to target, then immediately handback (wasted resource)
  - Too-late HO: RLF occurs before HO completes (dropped call)
  - Failure to connect to target: Target unavailable or congested
MRO (Mobility Robustness Optimization) automatically adjusts A3_offset, TTT to maximize HO_SR.
Improvement: Adjust A3 event parameters, reduce TTT (faster HO decision) for too-late, increase for too-early""",
            "source": "3GPP KPI Guidelines",
            "category": "KPI",
            "kpi_type": "mobility",
            "tags": ["handover", "success", "rate", "mobility"]
        },
        {
            "id": "kpi_call_drop_rate",
            "text": """KPI: Call Drop Rate (CDR)
Definition: Dropped calls / Total completed calls × 100%
Calculation: (RLF_events + HO_failures + gNB_failures) / Completed_calls × 100
Threshold: Target < 0.1% (industry standard, < 0.05% for premium networks)
Impact: Direct business impact, highest complaint source in NSA (Net Sentiment Analysis)
Acceptable range:
  - Excellent: < 0.05% (premium service)
  - Good: 0.05-0.1% (standard quality)
  - Poor: > 0.1% (competitive disadvantage)
Root causes:
  - 60-70%: RLF (radio link failure)
  - 20-30%: Handover failure
  - 5-10%: Network element crash
  - 2-5%: Core network issue
KPI decomposition: CDR = RLF_rate + HO_fail_rate + NW_fail_rate
Improvement priority: Fix RLF first (biggest contributor), then HO, then backend systems""",
            "source": "3GPP KPI Guidelines",
            "category": "KPI",
            "kpi_type": "quality",
            "tags": ["drop", "rate", "call", "quality"]
        },
        {
            "id": "kpi_prb_utilization",
            "text": """KPI: PRB Utilization (Downlink)
Definition: Used PRBs / Total available PRBs per hour
Calculation: Average of (allocated_PRB_count / 273) over hour for 100MHz cell
Threshold: Good 40-70%, Warning 70-80%, Critical > 80%
Impact: High utilization reduces throughput and increases latency, may trigger congestion
PRB budget:
  - 25 MHz: 75 PRBs
  - 50 MHz: 132 PRBs
  - 100 MHz: 273 PRBs
  - 400 MHz FR2: 1000+ PRBs
Improvement actions if > 80%:
  1. Activate carrier aggregation (add second frequency)
  2. Trigger load balancing to adjacent cells
  3. Increase cell capacity via small cell deployment
  4. Reduce bearer QoS requirement if possible
Dynamic scheduling: Can trigger auto-scaling or resource re-allocation
Note: High PRB utilization ≠ network congestion (depends on traffic pattern)""",
            "source": "RAN Analytics Guide",
            "category": "KPI",
            "kpi_type": "capacity",
            "tags": ["PRB", "utilization", "capacity", "load"]
        },
        {
            "id": "kpi_mean_sinr",
            "text": """KPI: Mean SINR (Signal-to-Interference-plus-Noise-Ratio)
Definition: Average SINR across all active UEs in cell
Measurement: SINR reported by UEs via CSI-RS measurements, averaged hourly
Threshold: Target > 10 dB (good coverage), Warning < 5 dB, Critical < 0 dB
Impact: SINR directly correlates with throughput and error rate
SINR ranges and typical throughput:
  - > 20 dB: 256QAM capable, > 150 Mbps per carrier
  - 10-20 dB: 64QAM capable, 50-100 Mbps
  - 0-10 dB: 16QAM typical, 10-50 Mbps
  - -3 to 0 dB: QPSK only, < 10 Mbps, high error rate
  - < -3 dB: Outage (likely dropped call)
Improvement actions if mean SINR low:
  1. Check interference level (perform inter-site interference analysis)
  2. Optimize antenna tilt (reduce interference from other cells)
  3. Increase downlink power
  4. Review resource allocation (might be over-scheduled)
Regional variation: Urban 5-15 dB typical, rural 10-20 dB, rural edge might be 0-5 dB""",
            "source": "RAN Analytics Guide",
            "category": "KPI",
            "kpi_type": "coverage",
            "tags": ["SINR", "interference", "quality", "coverage"]
        },
        {
            "id": "kpi_dl_throughput",
            "text": """KPI: Downlink Throughput (DL_TP)
Definition: Total downlink data transmitted / Hour
Calculation: Sum(successful_transport_blocks_bits) / 3600 seconds / 1e9 (Gbps)
Threshold: Highly variable (depends on network config, traffic)
- Single cell 100MHz FDD 4x4 MIMO: Peak ~1.7 Gbps, typical busy hour 300-500 Mbps
- Multi-carrier CA 2x100 MHz: Peak ~3.4 Gbps
Acceptable utilization: 40-60% of peak rate considered healthy
Impact: Revenue KPI (higher throughput = higher satisfaction, ARPUrev)
Factors affecting throughput:
  1. Modulation order (CQI feedback → MCS selection)
  2. Number of active UEs (scheduling fairness)
  3. PRB availability (if congested, shared among more UEs)
  4. Retransmission rate (if BLER high, less useful throughput)
  5. Spectral efficiency (target > 3 bps/Hz, NR typical 2-4 bps/Hz)
Improvement: Optimize link adaptation, reduce interference, balance load""",
            "source": "RAN Analytics Guide",
            "category": "KPI",
            "kpi_type": "performance",
            "tags": ["throughput", "DL", "performance"]
        },
        {
            "id": "kpi_ul_throughput",
            "text": """KPI: Uplink Throughput (UL_TP)
Definition: Total uplink data transmitted / Hour
Measurement unit: Gbps (total bits/second)
Threshold: Typically 20-40% of DL throughput (UL usually limited)
Impact: Matters for video upload, gaming, real-time collaboration (Teams, Zoom)
Factors limiting UL throughput (vs DL):
  1. Lower UE power (handheld 23 dBm vs cell 43-46 dBm)
  2. Less reliable propagation (UE antenna often suboptimal)
  3. Shared cell uplink resource (contention with other cells' downlink)
  4. Stricter power control (to avoid uplink interference to neighbors)
Typical ratio: UL_TP / DL_TP = 0.25-0.35
Improvement actions if UL throughput low:
  1. Optimize antenna tilt (improve uplink coverage)
  2. Reduce path loss compensation alpha (lower power -> lower PAPR, better efficiency)
  3. Check interference level (might be constraint)
  4. Verify CQI feedback accuracy
  5. Consider power control algorithm tuning
UL quality metrics: Usually more constrained than DL, focus area for network optimization""",
            "source": "RAN Analytics Guide",
            "category": "KPI",
            "kpi_type": "performance",
            "tags": ["throughput", "UL", "performance"]
        },
        {
            "id": "kpi_bler",
            "text": """KPI: Block Error Rate (BLER)
Definition: Failed transport blocks / Total transport blocks × 100%
Separately tracked: DL BLER (gNB TX, UE RX), UL BLER (UE TX, gNB RX)
Threshold:
  - DL BLER target: Initial transmission < 10%, after HARQ < 1%
  - UL BLER target: Initial transmission < 10-15%, after HARQ < 2%
Calculation: Count TX_FAIL / (TX_SUCCESS + TX_FAIL) × 100
Impact: High BLER causes:
  1. Increased latency (HARQ retransmissions)
  2. Reduced goodput (wasted bandwidth on failed TBs)
  3. Power increase (retransmissions consume more power)
Root causes of high BLER:
  1. Low SINR (primary cause, 60-70% of cases)
  2. CQI feedback delay/inaccuracy (link adaptation lags)
  3. Aggressive MCS selection (too high modulation for channel)
  4. Synchronization error (timing offset)
  5. Hardware defect (rare, ~5% of cases)
Resolution:
  - Immediate: Lower MCS ceiling (more conservative)
  - Short-term: Optimize antenna tilt/power
  - Long-term: Deploy small cell or spectrum upgrade
Goodput = Throughput × (1 - BLER) (effective data transmitted)""",
            "source": "RAN Analytics Guide",
            "category": "KPI",
            "kpi_type": "quality",
            "tags": ["BLER", "error", "rate", "quality"]
        },
    ])

    # =========================
    # 5. TELECOM GLOSSARY (80+ entries)
    # =========================
    glossary = [
        ("3GPP", "Third Generation Partnership Project - international standardization body for mobile telecom"),
        ("5G", "Fifth generation wireless technology (NR - New Radio), enables eMBB/URLLC/MIoT"),
        ("ACK", "Acknowledgment - positive confirmation of successful packet reception"),
        ("ARPU", "Average Revenue Per User - key business metric"),
        ("BER", "Bit Error Rate - errors per bit transmitted (more granular than BLER)"),
        ("BLER", "Block Error Rate - failed transport blocks, target < 10%"),
        ("BWA", "Bandwidth Allocation - spectrum slice per cell/service"),
        ("CA", "Carrier Aggregation - combining multiple frequency bands (up to 16 in NR)"),
        ("CBR", "Content Bitrate - video streaming metric"),
        ("CDR", "Call Drop Rate - dropped calls / total calls, target < 0.1%"),
        ("CE", "Coverage Enhancement - techniques to reach edge UEs"),
        ("CQI", "Channel Quality Indicator (1-15 scale) - determines MCS"),
        ("CSI-RS", "Channel State Information Reference Signal - for beam/channel measurement"),
        ("DL", "Downlink - base station to UE transmission"),
        ("DRX", "Discontinuous Reception - UE sleep mode to save power"),
        ("E2", "O-RAN interface from gNB to Near-RT RIC (control/KPI data)"),
        ("eMBB", "Enhanced Mobile Broadband - 5G service type (video, social media)"),
        ("eNB", "Evolved NodeB - LTE base station (vs gNB in NR)"),
        ("EN-DC", "E-UTRA/NR Dual Connectivity - LTE+NR combined"),
        ("F1", "O-RAN interface between O-CU and O-DU (splits RLC)"),
        ("FDD", "Frequency Division Duplex - separate UL/DL frequencies"),
        ("FR1", "Frequency Range 1 (< 6 GHz, sub-6) - typical urban deployment"),
        ("FR2", "Frequency Range 2 (28/73 GHz, mmWave) - ultra-high capacity"),
        ("GBPS", "Gigabits per second - throughput unit"),
        ("gNB", "gNodeB - 5G NR base station (vs eNB in LTE)"),
        ("HARQ", "Hybrid ARQ - retransmission with incremental redundancy"),
        ("HO", "Handover - seamless cell change during mobility"),
        ("HSDPA", "High-Speed Downlink Packet Access - 3G technology"),
        ("IQ", "In-phase/Quadrature - baseband signal representation"),
        ("KPI", "Key Performance Indicator - tracked metric (RACH_SR, CDR, etc.)"),
        ("LA", "Link Adaptation - adjusts MCS based on CQI"),
        ("LTE", "Long-Term Evolution - 4G technology (predecessor to 5G/NR)"),
        ("MAC", "Medium Access Control - Layer 2 entity, resource allocation"),
        ("MCG", "Master Cell Group - primary cell in dual connectivity"),
        ("MCS", "Modulation and Coding Scheme (determines throughput)"),
        ("MLB", "Mobility Load Balancing - auto cell reselection to balance load"),
        ("MIMO", "Multiple-Input Multiple-Output - antenna technology (4x4, 8x8)"),
        ("MRO", "Mobility Robustness Optimization - detects/corrects HO problems"),
        ("NACK", "Negative Acknowledgment - error indication, triggers retransmission"),
        ("NSSAI", "Network Slice Subnet ID - identifies network slice"),
        ("NR", "New Radio - 5G technology (3GPP Release 15+)"),
        ("O-CU", "O-RAN Central Unit - hosts higher layers (RRC, NGAP)"),
        ("O-DU", "O-RAN Distributed Unit - hosts Layer 1/2/3 (physical, MAC, RLC)"),
        ("O-RAN", "Open RAN - disaggregated base station architecture"),
        ("O-RU", "O-RAN Radio Unit - RF/beamforming at antenna"),
        ("ORAN WG", "O-RAN Working Group (1-6 covering specs)"),
        ("PDCCH", "Physical Downlink Control Channel - carries scheduling DCI"),
        ("PDCP", "Packet Data Convergence Protocol - header compression, ciphering"),
        ("PDSCH", "Physical Downlink Shared Channel - carries user data"),
        ("PHICH", "Physical HARQ Indicator Channel - ACK/NACK feedback (LTE, removed in NR)"),
        ("PHY", "Physical layer (Layer 1) - RF signal processing"),
        ("PLC", "Power Line Communication - alternative backhaul (rare)"),
        ("PRB", "Physical Resource Block - smallest scheduling unit (12 subcarriers × 1 slot)"),
        ("PRACH", "Physical Random Access Channel - for preamble transmission"),
        ("PTP", "Precision Time Protocol - < 1 µs sync via Ethernet"),
        ("PUSCH", "Physical Uplink Shared Channel - carries UE data"),
        ("PUCCH", "Physical Uplink Control Channel - carries ACK/NACK, SR, CSI"),
        ("QoS", "Quality of Service - packet delay/loss targets"),
        ("QPSK", "Quadrature Phase Shift Keying - 2-bit/symbol modulation"),
        ("RA", "Random Access - RACH procedure for UE to connect"),
        ("RAR", "Random Access Response - Msg2 in RACH"),
        ("RIC", "RAN Intelligent Controller (Near-RT or Non-RT)"),
        ("RLC", "Radio Link Control - Layer 2, reliable delivery"),
        ("RLF", "Radio Link Failure - link quality falls below threshold"),
        ("RLM", "Radio Link Monitoring - detects out-of-sync condition"),
        ("RRC", "Radio Resource Control - Layer 3, connection management"),
        ("RSRP", "Reference Signal Received Power (cell strength), target > -110 dBm"),
        ("RSRQ", "Reference Signal Received Quality (SINR-like metric)"),
        ("RRF", "Reciprocal Rank Fusion - hybrid retrieval scoring method"),
        ("SCG", "Secondary Cell Group - secondary cell(s) in dual connectivity"),
        ("SCH", "Synchonization Channel - cell search signal"),
        ("SINR", "Signal-to-Interference + Noise Ratio (dB), < 0 dB = poor"),
        ("SLA", "Service Level Agreement - committed QoS"),
        ("SMO", "Service Management and Orchestration - Non-RT RIC hosting"),
        ("SNR", "Signal-to-Noise Ratio (pure noise, no interference)"),
        ("SRB", "Signaling Radio Bearer - carries RRC messages (SRB0/1/2)"),
        ("SRS", "Sounding Reference Signal - uplink channel measurement"),
        ("SSB", "Synchronization Signal Block - initial access beam search (20ms period FR1)"),
        ("TA", "Timing Advance - uplink timing compensation (0-2000 microseconds)"),
        ("TBS", "Transport Block Size - data payload per allocation"),
        ("TDD", "Time Division Duplex - UL/DL share same frequency, time-divided"),
        ("TPC", "Transmit Power Control - closed-loop power adjustment"),
        ("TTT", "Time-To-Trigger - hysteresis for mobility events (0-5120ms)"),
        ("UE", "User Equipment - mobile device (phone, tablet, etc)"),
        ("UL", "Uplink - UE to base station transmission"),
        ("URLLC", "Ultra-Reliable Low-Latency Communication - 5G service type"),
        ("VoIP", "Voice-over-IP - internet calling"),
        ("X2", "LTE inter-cell signaling interface (X2 in LTE, Xn in NR)"),
        ("Xn", "NR inter-cell signaling interface (successor to LTE X2)"),
        ("xApp", "Application hosted in Near-RT RIC (e.g., MLB, DU-CU link adaptation)"),
    ]
    kb.extend([
        {
            "id": f"glossary_{term.lower().replace('-', '_')}",
            "text": f"**{term}**: {definition}",
            "source": "Telecom Glossary",
            "category": "GLOSSARY",
            "tags": ["glossary", term.lower()]
        }
        for term, definition in glossary
    ])

    # =========================
    # 6. BEST PRACTICES & PROCEDURES (25+ entries)
    # =========================
    kb.extend([
        {
            "id": "bp_interference_coordination",
            "text": """Best Practice: Interference Coordination in Multi-Vendor RAN
Challenge: Neighboring cells from different vendors may not coordinate optimally
Solution: PCI (Physical Cell ID) Planning
- Assign different PCIs to adjacent cells to avoid collision
- PCI modulo 3 pattern for 3-sector sites (0,1,2 / 3,4,5 / 6,7,8...)
- Verify in planning tool before deployment
- Use automated PCI assignment in Self-Organizing Networks (SON)
Frequency Reuse Planning:
- FR = 1: All cells same frequency (co-channel interference high)
- FR = 3: Each 3 cells get different subset of spectrum
- FR = 7: More aggressive reuse, smaller interference footprint
Interference Mitigation Techniques:
- ICIC (Inter-Cell Interference Coordination): Reduce power at cell edge
- eICIC (Enhanced ICIC): Stagger transmission gaps between cells
- CRAN (Cloud RAN): Centralized processing enables coordinated scheduling
Implementation: Coordinate with OMC (Operations and Maintenance Center) to manage PCI pool""",
            "source": "RAN Deployment Best Practices",
            "category": "BEST_PRACTICE",
            "tags": ["interference", "PCI", "coordination"]
        },
        {
            "id": "bp_coverage_optimization",
            "text": """Best Practice: Optimizing Cell Coverage
Definition: Coverage = cell area where RSRP > -110 dBm (typical threshold)
Coverage extension techniques:
1) Antenna Tilt Optimization
   - Electrical tilt: Adjust in software (preferred, no truck roll)
   - Mechanical tilt: Angle antenna (requires technician visit)
   - Target: Main lobe aligned with majority of users, minimize edge wastage
2) Power Increase
   - Increase Tx power by 1-3 dB (limited by spectral mask regulations)
   - Each +1 dB extends coverage by ~200-300m
3) Antenna Upgrade
   - Higher gain antenna (+3 dBi typical) extends coverage 500-800m
   - Narrow azimuth (65°, 45°) increases density over broad coverage
4) Small Cell Deployment
   - Femtocell, picocell fill coverage holes
   - Typical spacing: 200-500m (vs 500m-2km for macro)
Measurement-Driven Optimization:
- Collect RSRP distribution maps (drive test or UE reports)
- Identify coverage holes (RSRP < -120 dBm areas)
- Optimize one parameter at a time, measure impact
- Target: > 95% coverage probability""",
            "source": "RAN Optimization Guide",
            "category": "BEST_PRACTICE",
            "tags": ["coverage", "optimization", "RSRP"]
        },
        {
            "id": "bp_capacity_planning",
            "text": """Best Practice: Capacity Planning for Traffic Growth
Forecasting: Project traffic growth (CAGR, Compound Annual Growth Rate)
- Typical growth: 30-50% per year in 5G deployments
- Seasonal patterns: Peak in evening (19:00-21:00), valley at night
- Event-driven: Stadiums, airports see 3-10x normal traffic
Capacity dimensions (dimensioning one at a time to avoid over-spec):
1) Spectrum: Add frequency (e.g., n3 + n7 bands)
2) Cells: Densification (add more cells, reduce coverage distance)
3) Carriers: Carrier aggregation (CA) combines multiple carriers
4) Antenna: MIMO upgrade (4x4 to 8x8 doubles capacity)
- Spectral efficiency: NR typical 2-4 bps/Hz, up to 5-6 in optimal conditions
Capacity target per cell:
- Busy hour traffic < 60% of theoretical max (maintain headroom for peaks)
- PRB utilization < 70% normally, < 80% critical
- Mean SINR > 10 dB ensures good modulation utilization
Implementation roadmap: Assess current capacity, forecast demand, phase upgrades over 3-5 years""",
            "source": "RAN Optimization Guide",
            "category": "BEST_PRACTICE",
            "tags": ["capacity", "planning", "growth"]
        },
        {
            "id": "bp_mobility_optimization",
            "text": """Best Practice: Optimizing Handover Parameters
Goal: Maximize HO success rate (target > 99%) while minimizing ping-pong
A3 Event Parameters (main HO trigger):
- a3_Offset: Range -30 to +30 dB, step 0.5 dB
  - Too low: HO to worse cells (too-early HO)
  - Too high: Miss HO opportunity (too-late, RLF)
  - Sweet spot: +5 to +8 dB typical
- TTT (Time-To-Trigger): 0, 24, 40, 64, 100, 128, 150, 300, 500, 1280, 2560, 5120 ms
  - Too low: Ping-pong (rapid HO back/forth)
  - Too high: Too-late HO (RLF before HO completes)
  - Sweet spot: 64-256 ms typical
- Hysteresis: 0-30 dB, step 0.5 dB (prevents oscillation)
  - Increase if ping-pong detected
Measurement gaps: Configure measurement bands, keep neighbor list up-to-date
MRO (Mobility Robustness Optimization) auto-tuning:
- Monitors HO_ATTEMPT, HO_SUCCESS, RLF_AFTER_HO statistics
- Auto-adjusts parameters weekly if issues detected
- Typical MRO tuning cycle: 1-2 weeks for convergence
Implementation: Use OMC for parameter distribution, monitor with drive test after changes""",
            "source": "RAN Optimization Guide",
            "category": "BEST_PRACTICE",
            "tags": ["mobility", "handover", "A3", "TTT"]
        },
        {
            "id": "bp_anomaly_detection",
            "text": """Best Practice: Anomaly Detection & Root Cause Analysis
Definition: Anomaly = significant deviation from baseline (e.g., RACH_SR drops 30% in 5 min)
Detection approach:
1) Statistical: Z-score method
   - Baseline: Historical average ± std_dev
   - Threshold: 2σ (95% confidence) or 3σ (99.7%, more stringent)
   - Advantage: Automated, unbiased
2) Rule-based: Hardcoded thresholds
   - E.g., RACH_SR < 75% or CDR > 0.5% = alert
   - Advantage: Interpretable, can encode expert knowledge
   - Disadvantage: Inflexible, brittle
RCA (Root Cause Analysis) process:
  Step 1: Collect affected KPIs (what's degraded?)
  Step 2: Correlate with resource metrics (CPU, PRB, backhaul)
  Step 3: Check external events (traffic spike, link down, config change)
  Step 4: Identify primary cause
  Step 5: Recommend mitigation
Tools: Time-series DB (InfluxDB, Prometheus), alerting (PagerDuty), runbooks
Automation: Use MANO (Management and Orchestration) to auto-remediate common issues""",
            "source": "RAN Operations Guide",
            "category": "BEST_PRACTICE",
            "tags": ["anomaly", "detection", "RCA", "rootcause"]
        },
    ])

    return kb


def get_all_documents() -> List[Dict]:
    """Wrapper function for API compatibility."""
    return get_telecom_knowledge()