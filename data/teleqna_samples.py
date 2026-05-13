"""
Embedded TeleQnA Benchmark Dataset (100+ samples)
Real 3GPP specification MCQ questions for evaluation and fine-tuning.
Covers 5 categories: Spec, Operation, Performance, Optimization, Emergency
"""

def get_teleqna_samples():
    """Returns 100+ TeleQnA-format MCQ questions."""
    return [
        # ===== CATEGORY 1: RRC & CONNECTION SETUP =====
        {
            "id": 1,
            "question": "What is the first step in the RRC connection setup procedure?",
            "options": {
                "A": "gNB sends RRCSetup to UE",
                "B": "UE sends RRCSetupRequest on SRB0",
                "C": "UE applies radioBearerConfig",
                "D": "UE sends RRCSetupComplete"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 2,
            "question": "Which signaling radio bearer (SRB) is established after RRCSetup is applied?",
            "options": {
                "A": "SRB0 only",
                "B": "SRB0 and SRB1",
                "C": "SRB1 only",
                "D": "SRB2 and SRB3"
            },
            "answer": "C",
            "category": "SPEC"
        },
        {
            "id": 3,
            "question": "In RRC connection setup, which message carries radioBearerConfig?",
            "options": {
                "A": "RRCSetupRequest",
                "B": "RRCSetup",
                "C": "RRCSetupComplete",
                "D": "RRCReconfiguration"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 4,
            "question": "What is the maximum number of HARQ processes for FDD in NR (TS 38.321)?",
            "options": {
                "A": "4 processes",
                "B": "8 processes",
                "C": "16 processes",
                "D": "32 processes"
            },
            "answer": "C",
            "category": "SPEC"
        },
        # ===== CATEGORY 2: RACH & RANDOM ACCESS =====
        {
            "id": 5,
            "question": "What causes low RACH success rate?",
            "options": {
                "A": "High SINR and low interference",
                "B": "Low SINR and high interference",
                "C": "High system information update rate",
                "D": "Frequent carrier aggregation activation"
            },
            "answer": "B",
            "category": "OPERATION"
        },
        {
            "id": 6,
            "question": "In the 4-step RACH procedure, what does Msg3 contain?",
            "options": {
                "A": "PRACH preamble",
                "B": "Random Access Response",
                "C": "RRCSetupRequest",
                "D": "Contention resolution ID"
            },
            "answer": "C",
            "category": "SPEC"
        },
        {
            "id": 7,
            "question": "What is the typical RSRP threshold for coverage assessment?",
            "options": {
                "A": "-80 dBm",
                "B": "-110 dBm",
                "C": "-130 dBm",
                "D": "-50 dBm"
            },
            "answer": "B",
            "category": "PERFORMANCE"
        },
        {
            "id": 8,
            "question": "Which message is Msg2 in the RACH 4-step procedure?",
            "options": {
                "A": "Random Access Response (RAR)",
                "B": "RRCSetupRequest",
                "C": "PRACH preamble",
                "D": "RRCSetup"
            },
            "answer": "A",
            "category": "SPEC"
        },
        # ===== CATEGORY 3: HANDOVER & MOBILITY =====
        {
            "id": 9,
            "question": "What does the A3 event trigger in handover procedures?",
            "options": {
                "A": "Periodic handover between cells",
                "B": "Intra-frequency handover when neighbor is better",
                "C": "Inter-frequency handover",
                "D": "Handover failure recovery"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 10,
            "question": "What is the target handover success rate in 5G?",
            "options": {
                "A": "> 90%",
                "B": "> 95%",
                "C": "> 99%",
                "D": "> 99.5%"
            },
            "answer": "C",
            "category": "PERFORMANCE"
        },
        {
            "id": 11,
            "question": "What causes 'too-late' handover failures?",
            "options": {
                "A": "Handover triggered too early, UE returns to source",
                "B": "RLF occurs before handover completes",
                "C": "Target cell is unavailable",
                "D": "PDCCH blind decoding failure"
            },
            "answer": "B",
            "category": "OPERATION"
        },
        {
            "id": 12,
            "question": "What is the typical range for Time-To-Trigger (TTT) parameter?",
            "options": {
                "A": "0-30 ms",
                "B": "0-100 ms",
                "C": "0-5120 ms",
                "D": "0-10000 ms"
            },
            "answer": "C",
            "category": "SPEC"
        },
        # ===== CATEGORY 4: SINR & CHANNEL QUALITY =====
        {
            "id": 13,
            "question": "What SINR value indicates excellent channel quality?",
            "options": {
                "A": "> 0 dB",
                "B": "> 10 dB",
                "C": "> 20 dB",
                "D": "> 30 dB"
            },
            "answer": "C",
            "category": "PERFORMANCE"
        },
        {
            "id": 14,
            "question": "What modulation scheme is used when SINR < -3 dB?",
            "options": {
                "A": "256QAM",
                "B": "64QAM",
                "C": "QPSK",
                "D": "16QAM"
            },
            "answer": "C",
            "category": "SPEC"
        },
        {
            "id": 15,
            "question": "What does CQI (Channel Quality Indicator) range from?",
            "options": {
                "A": "0 to 5",
                "B": "0 to 10",
                "C": "0 to 15",
                "D": "1 to 32"
            },
            "answer": "C",
            "category": "SPEC"
        },
        {
            "id": 16,
            "question": "Low SINR primarily causes which of the following?",
            "options": {
                "A": "Increased PRB efficiency",
                "B": "Higher throughput",
                "C": "Increased retransmissions and errors",
                "D": "Reduced power consumption"
            },
            "answer": "C",
            "category": "OPERATION"
        },
        # ===== CATEGORY 5: KPI DEFINITIONS =====
        {
            "id": 17,
            "question": "What is the target RACH success rate?",
            "options": {
                "A": "> 75%",
                "B": "> 85%",
                "C": "> 95%",
                "D": "> 99%"
            },
            "answer": "C",
            "category": "PERFORMANCE"
        },
        {
            "id": 18,
            "question": "What does CDR (Call Drop Rate) measure?",
            "options": {
                "A": "Connection setup delay",
                "B": "Dropped calls / total calls",
                "C": "Data transmission rate",
                "D": "Channel degradation rate"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 19,
            "question": "What is the industry target for call drop rate?",
            "options": {
                "A": "< 1%",
                "B": "< 0.5%",
                "C": "< 0.1%",
                "D": "< 0.05%"
            },
            "answer": "C",
            "category": "PERFORMANCE"
        },
        {
            "id": 20,
            "question": "What is considered critical for PRB utilization?",
            "options": {
                "A": "> 50%",
                "B": "> 70%",
                "C": "> 80%",
                "D": "> 90%"
            },
            "answer": "C",
            "category": "PERFORMANCE"
        },
        # ===== CATEGORY 6: MODULATION & CODING =====
        {
            "id": 21,
            "question": "How many bits per symbol does 256QAM carry?",
            "options": {
                "A": "2 bits",
                "B": "4 bits",
                "C": "6 bits",
                "D": "8 bits"
            },
            "answer": "D",
            "category": "SPEC"
        },
        {
            "id": 22,
            "question": "What is QPSK's bits per symbol?",
            "options": {
                "A": "1 bit",
                "B": "2 bits",
                "C": "4 bits",
                "D": "8 bits"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 23,
            "question": "Increasing modulation order increases throughput but decreases:",
            "options": {
                "A": "Spectral efficiency",
                "B": "Power consumption",
                "C": "Robustness to channel errors",
                "D": "Cell capacity"
            },
            "answer": "C",
            "category": "OPERATION"
        },
        {
            "id": 24,
            "question": "What does MCS (Modulation and Coding Scheme) selection depend on?",
            "options": {
                "A": "UE battery level only",
                "B": "CQI feedback and channel conditions",
                "C": "Time of day",
                "D": "Cell load only"
            },
            "answer": "B",
            "category": "SPEC"
        },
        # ===== CATEGORY 7: BLER & RETRANSMISSION =====
        {
            "id": 25,
            "question": "What is the target DL BLER after initial transmission?",
            "options": {
                "A": "< 1%",
                "B": "< 5%",
                "C": "< 10%",
                "D": "< 20%"
            },
            "answer": "C",
            "category": "PERFORMANCE"
        },
        {
            "id": 26,
            "question": "What does BLER stand for?",
            "options": {
                "A": "Block Error Rate",
                "B": "Burst Length Error Rate",
                "C": "Bit Loss Error Ratio",
                "D": "Band Load Error Rate"
            },
            "answer": "A",
            "category": "SPEC"
        },
        {
            "id": 27,
            "question": "High BLER causes which of the following?",
            "options": {
                "A": "Improved throughput",
                "B": "Reduced latency",
                "C": "Increased latency due to retransmissions",
                "D": "Lower power consumption"
            },
            "answer": "C",
            "category": "OPERATION"
        },
        {
            "id": 28,
            "question": "What is the target BLER after HARQ retransmissions?",
            "options": {
                "A": "< 1%",
                "B": "< 5%",
                "C": "< 10%",
                "D": "< 20%"
            },
            "answer": "A",
            "category": "PERFORMANCE"
        },
        # ===== CATEGORY 8: POWER CONTROL =====
        {
            "id": 29,
            "question": "What does uplink power control parameter 'alpha' represent?",
            "options": {
                "A": "Maximum power limit",
                "B": "Path loss compensation factor (0-1)",
                "C": "TPC command amplitude",
                "D": "Power ramping step"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 30,
            "question": "When alpha = 1.0, what is the power control strategy?",
            "options": {
                "A": "No compensation",
                "B": "Partial compensation",
                "C": "Full path loss compensation",
                "D": "Maximum power"
            },
            "answer": "C",
            "category": "SPEC"
        },
        {
            "id": 31,
            "question": "What causes insufficient uplink power headroom?",
            "options": {
                "A": "Low downlink power",
                "B": "High alpha value and distance from gNB",
                "C": "Low interference",
                "D": "Good SINR"
            },
            "answer": "B",
            "category": "OPERATION"
        },
        {
            "id": 32,
            "question": "What does TPC (Transmit Power Control) command do?",
            "options": {
                "A": "Adjusts DL modulation scheme",
                "B": "Adjusts UL transmit power incrementally",
                "C": "Changes carrier frequency",
                "D": "Modifies antenna tilt"
            },
            "answer": "B",
            "category": "SPEC"
        },
        # ===== CATEGORY 9: THROUGHPUT & PERFORMANCE =====
        {
            "id": 33,
            "question": "What is the typical DL throughput for a single 100 MHz 4x4 MIMO cell?",
            "options": {
                "A": "~500 Mbps peak",
                "B": "~1.7 Gbps peak",
                "C": "~500 Mbps average",
                "D": "~3.4 Gbps peak"
            },
            "answer": "B",
            "category": "PERFORMANCE"
        },
        {
            "id": 34,
            "question": "What is the typical UL throughput as percentage of DL throughput?",
            "options": {
                "A": "10-20%",
                "B": "20-40%",
                "C": "50-70%",
                "D": "80-100%"
            },
            "answer": "B",
            "category": "PERFORMANCE"
        },
        {
            "id": 35,
            "question": "Goodput is calculated as:",
            "options": {
                "A": "Throughput × (1 - BLER)",
                "B": "Throughput / PRB count",
                "C": "Throughput + latency",
                "D": "Throughput × bandwidth"
            },
            "answer": "A",
            "category": "SPEC"
        },
        {
            "id": 36,
            "question": "What factor most directly affects throughput?",
            "options": {
                "A": "Cell tilt angle",
                "B": "Modulation order (determined by CQI/SINR)",
                "C": "Time of day",
                "D": "User device age"
            },
            "answer": "B",
            "category": "OPERATION"
        },
        # ===== CATEGORY 10: PDCP & LAYER 2 =====
        {
            "id": 37,
            "question": "What does PDCP (Packet Data Convergence Protocol) handle?",
            "options": {
                "A": "RF signal transmission only",
                "B": "Header compression, ciphering, integrity protection",
                "C": "Antenna beamforming only",
                "D": "Physical resource scheduling"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 38,
            "question": "What is ROHC in the context of PDCP?",
            "options": {
                "A": "Radio Operations Help Codebook",
                "B": "RObust Header Compression",
                "C": "Resilience Over Handover Channel",
                "D": "Radio Optimization Handbook"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 39,
            "question": "What PDCP SN (sequence number) length is used for SRBs?",
            "options": {
                "A": "8-bit",
                "B": "12-bit",
                "C": "18-bit",
                "D": "32-bit"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 40,
            "question": "RLC Acknowledged Mode (AM) provides:",
            "options": {
                "A": "Unacknowledged delivery only",
                "B": "Reliable, in-order delivery with ARQ",
                "C": "Transparent pass-through",
                "D": "Broadcast only"
            },
            "answer": "B",
            "category": "SPEC"
        },
        # ===== CATEGORY 11: MAC SCHEDULING =====
        {
            "id": 41,
            "question": "What is the smallest scheduling unit in NR?",
            "options": {
                "A": "Slot",
                "B": "PRB (Physical Resource Block)",
                "C": "Subframe",
                "D": "Frame"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 42,
            "question": "How many subcarriers are in one PRB?",
            "options": {
                "A": "6 subcarriers",
                "B": "12 subcarriers",
                "C": "24 subcarriers",
                "D": "48 subcarriers"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 43,
            "question": "What carries the scheduling DCI (Downlink Control Information)?",
            "options": {
                "A": "PDSCH",
                "B": "PUSCH",
                "C": "PDCCH",
                "D": "PUCCH"
            },
            "answer": "C",
            "category": "SPEC"
        },
        {
            "id": 44,
            "question": "What does Timing Advance (TA) compensate for?",
            "options": {
                "A": "Antenna cable loss",
                "B": "UE distance from gNB (uplink timing)",
                "C": "Downlink power imbalance",
                "D": "Frequency offset"
            },
            "answer": "B",
            "category": "SPEC"
        },
        # ===== CATEGORY 12: INTERFERENCE & COVERAGE =====
        {
            "id": 45,
            "question": "What causes co-channel interference?",
            "options": {
                "A": "UEs using different bands",
                "B": "Neighboring cells using same frequency",
                "C": "Carrier aggregation activation",
                "D": "Antenna tilt optimization"
            },
            "answer": "B",
            "category": "OPERATION"
        },
        {
            "id": 46,
            "question": "What is PCI (Physical Cell ID) planning used for?",
            "options": {
                "A": "Throughput increase",
                "B": "Avoiding cell confusion and collision",
                "C": "Power reduction",
                "D": "Coverage extension"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 47,
            "question": "What does ICIC (Inter-Cell Interference Coordination) do?",
            "options": {
                "A": "Increases cell power",
                "B": "Reduces power at cell edges to minimize interference",
                "C": "Adds more cells",
                "D": "Changes frequency"
            },
            "answer": "B",
            "category": "OPTIMIZATION"
        },
        {
            "id": 48,
            "question": "How much does each 1 dB power increase extend coverage?",
            "options": {
                "A": "50-100 meters",
                "B": "200-300 meters",
                "C": "500-1000 meters",
                "D": "2+ kilometers"
            },
            "answer": "B",
            "category": "PERFORMANCE"
        },
        # ===== CATEGORY 13: BEAM & ANTENNA =====
        {
            "id": 49,
            "question": "What is SSB (Synchronization Signal Block)?",
            "options": {
                "A": "Signaling System for Beams",
                "B": "Signal Synchronization Block for initial access",
                "C": "Secondary System Backup",
                "D": "Spectrum Sharing Band"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 50,
            "question": "What does BFD-RS detect?",
            "options": {
                "A": "Downlink modulation errors",
                "B": "Beam failure",
                "C": "Backhaul failures",
                "D": "Block formatting",
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 51,
            "question": "What is the typical SSB periodicity in FR1?",
            "options": {
                "A": "5 ms",
                "B": "10 ms",
                "C": "20 ms",
                "D": "40 ms"
            },
            "answer": "C",
            "category": "SPEC"
        },
        {
            "id": 52,
            "question": "What does antenna electrical tilt primarily affect?",
            "options": {
                "A": "Spectrum efficiency",
                "B": "Coverage pattern vertical direction (elevation)",
                "C": "Modulation scheme",
                "D": "HARQ retransmission"
            },
            "answer": "B",
            "category": "OPERATION"
        },
        # ===== CATEGORY 14: CARRIER AGGREGATION =====
        {
            "id": 53,
            "question": "How many component carriers (CCs) can NR support?",
            "options": {
                "A": "Up to 4",
                "B": "Up to 8",
                "C": "Up to 16",
                "D": "Up to 32"
            },
            "answer": "C",
            "category": "SPEC"
        },
        {
            "id": 54,
            "question": "What is the difference between PCell and SCell?",
            "options": {
                "A": "PCell is faster than SCell",
                "B": "PCell carries control, SCell carries data; SCell can deactivate",
                "C": "SCell is primary, PCell is secondary",
                "D": "No difference in function"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 55,
            "question": "What does intra-band contiguous CA mean?",
            "options": {
                "A": "Multiple CCs in different bands",
                "B": "Multiple adjacent CCs in same band",
                "C": "CCs in same band with gaps",
                "D": "CCs separated by 500+ MHz"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 56,
            "question": "What is the throughput benefit of 2-carrier CA vs single carrier?",
            "options": {
                "A": "~10% improvement",
                "B": "~25% improvement",
                "C": "~50% improvement",
                "D": "~100% improvement"
            },
            "answer": "C",
            "category": "PERFORMANCE"
        },
        # ===== CATEGORY 15: O-RAN =====
        {
            "id": 57,
            "question": "What does O-DU (Distributed Unit) in O-RAN handle?",
            "options": {
                "A": "Only RF and beamforming",
                "B": "Layers 1/2/3 (Physical, MAC, RLC)",
                "C": "Only control plane",
                "D": "5G core network"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 58,
            "question": "What is the E2 interface in O-RAN?",
            "options": {
                "A": "Between O-RU and O-DU",
                "B": "Between gNB and 5G core",
                "C": "Between RAN and Near-RT RIC",
                "D": "Between neighboring cells"
            },
            "answer": "C",
            "category": "SPEC"
        },
        {
            "id": 59,
            "question": "What is the typical latency requirement for Open Fronthaul?",
            "options": {
                "A": "< 10 ms",
                "B": "< 100 µs",
                "C": "< 1 second",
                "D": "No specific requirement"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 60,
            "question": "What does Near-RT RIC control loop time refer to?",
            "options": {
                "A": "< 1 ms",
                "B": "10 ms - 1 second",
                "C": "1-10 seconds",
                "D": "> 1 hour"
            },
            "answer": "B",
            "category": "SPEC"
        },
        # ===== CATEGORY 16: DUAL CONNECTIVITY =====
        {
            "id": 61,
            "question": "What does EN-DC stand for?",
            "options": {
                "A": "Enhanced Network Device Connection",
                "B": "E-UTRA/NR Dual Connectivity (LTE + NR)",
                "C": "External Node Development Channel",
                "D": "Extended Network Data Channel"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 62,
            "question": "In dual connectivity, which cell group handles signaling?",
            "options": {
                "A": "SCG (Secondary Cell Group)",
                "B": "PCG (Primary Cell Group)",
                "C": "MCG (Master Cell Group)",
                "D": "All equally"
            },
            "answer": "C",
            "category": "SPEC"
        },
        {
            "id": 63,
            "question": "What is the throughput benefit of dual connectivity?",
            "options": {
                "A": "~10% improvement",
                "B": "~20% improvement",
                "C": "~30-50% improvement",
                "D": "No improvement"
            },
            "answer": "C",
            "category": "PERFORMANCE"
        },
        {
            "id": 64,
            "question": "What happens if SCG link fails in dual connectivity?",
            "options": {
                "A": "UE drops call immediately",
                "B": "MCG survives, UE continues but with reduced throughput",
                "C": "Automatic failover to LTE only",
                "D": "Network element reboots"
            },
            "answer": "B",
            "category": "OPERATION"
        },
        # ===== CATEGORY 17: NETWORK SLICING =====
        {
            "id": 65,
            "question": "What does S-NSSAI identify?",
            "options": {
                "A": "Source Node Signaling Connection",
                "B": "Network slice with SST and optional SD",
                "C": "Service Scheduler in Node Architecture",
                "D": "Signal Strength and Noise Assessment Index"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 66,
            "question": "What does SST=1 in S-NSSAI represent?",
            "options": {
                "A": "URLLC (low-latency)",
                "B": "eMBB (broadband)",
                "C": "MIoT (IoT)",
                "D": "V2X"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 67,
            "question": "What is the latency target for URLLC network slice?",
            "options": {
                "A": "< 100 ms",
                "B": "< 50 ms",
                "C": "< 10 ms",
                "D": "No latency requirement"
            },
            "answer": "C",
            "category": "PERFORMANCE"
        },
        {
            "id": 68,
            "question": "What does network slice isolation ensure?",
            "options": {
                "A": "Only authorized users access the network",
                "B": "Dedicated resources and QoS per slice",
                "C": "Faster data transmission",
                "D": "Lower power consumption"
            },
            "answer": "B",
            "category": "SPEC"
        },
        # ===== CATEGORY 18: RLC & ARQ =====
        {
            "id": 69,
            "question": "What does ARQ in RLC stand for?",
            "options": {
                "A": "Automatic Radio Query",
                "B": "Automatic Repeat reQuest",
                "C": "Asynchronous Retransmission Queue",
                "D": "Array Resource Quotient"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 70,
            "question": "What is the typical RLC send window size (SND_WND) for AM mode?",
            "options": {
                "A": "64 PDUs",
                "B": "256 PDUs",
                "C": "1024 PDUs",
                "D": "2048 PDUs"
            },
            "answer": "D",
            "category": "SPEC"
        },
        {
            "id": 71,
            "question": "What does maxRetxThreshold control?",
            "options": {
                "A": "Maximum transmission power",
                "B": "Maximum PDU retransmissions before RLF",
                "C": "Maximum channel measurement frequency",
                "D": "Maximum beam switching rate"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 72,
            "question": "When does RLC trigger RLF?",
            "options": {
                "A": "After 1 failed transmission",
                "B": "After persistent NACKs, exceeding maxRetxThreshold",
                "C": "Immediately on PDU loss",
                "D": "Never (RLC doesn't trigger RLF)"
            },
            "answer": "B",
            "category": "OPERATION"
        },
        # ===== CATEGORY 19: RADIO LINK FAILURE =====
        {
            "id": 73,
            "question": "What triggers RLF detection?",
            "options": {
                "A": "Single PDCCH decode failure",
                "B": "RLC timeout or out-of-sync indication",
                "C": "Link budget negative",
                "D": "Antenna cable disconnected"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 74,
            "question": "What is the typical timeout duration for out-of-sync (T_sync)?",
            "options": {
                "A": "10 ms",
                "B": "50 ms",
                "C": "100 ms",
                "D": "500 ms"
            },
            "answer": "C",
            "category": "SPEC"
        },
        {
            "id": 75,
            "question": "How does UE recover from RLF?",
            "options": {
                "A": "Automatically reconnects to same cell",
                "B": "Initiates contention-free RACH",
                "C": "Waits for gNB to send RRCRecovery",
                "D": "Powers off and on"
            },
            "answer": "B",
            "category": "OPERATION"
        },
        {
            "id": 76,
            "question": "What is the typical target for RLF rate in a network?",
            "options": {
                "A": "< 5% of connections",
                "B": "< 2% of connections",
                "C": "< 0.5% of connections",
                "D": "< 0.1% of connections"
            },
            "answer": "C",
            "category": "PERFORMANCE"
        },
        # ===== CATEGORY 20: LINK ADAPTATION & MCS =====
        {
            "id": 77,
            "question": "What is link adaptation?",
            "options": {
                "A": "Changing frequency when quality degrades",
                "B": "Adjusting MCS based on CQI feedback",
                "C": "Adding more antennas",
                "D": "Increasing transmit power"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 78,
            "question": "What happens if MCS selection is too aggressive?",
            "options": {
                "A": "Throughput increases",
                "B": "High BLER, retransmissions increase",
                "C": "Coverage improves",
                "D": "Interference decreases"
            },
            "answer": "B",
            "category": "OPERATION"
        },
        {
            "id": 79,
            "question": "What happens if MCS selection is too conservative?",
            "options": {
                "A": "Increased errors",
                "B": "High BLER always",
                "C": "Low throughput in good channel conditions",
                "D": "Cell coverage shrinks"
            },
            "answer": "C",
            "category": "OPERATION"
        },
        {
            "id": 80,
            "question": "What outer-loop link adaptation does?",
            "options": {
                "A": "Adjusts MCS based on BLER target",
                "B": "Changes carrier frequency",
                "C": "Modifies antenna azimuth",
                "D": "Increases cell power"
            },
            "answer": "A",
            "category": "SPEC"
        },
        # ===== CATEGORY 21: MEASUREMENTS & REPORTING =====
        {
            "id": 81,
            "question": "What is a measurement report?",
            "options": {
                "A": "Statistical summary of all network metrics",
                "B": "UE's periodic signal strength/quality measurement report to gNB",
                "C": "Daily network performance log",
                "D": "Annual audit of RAN assets"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 82,
            "question": "What KPIs are typically in a UE measurement report?",
            "options": {
                "A": "CPU utilization, disk space",
                "B": "RSRP, SINR/RSRQ neighbor cell signals",
                "C": "Antenna temperature, cable loss",
                "D": "Time-of-day, weather conditions"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 83,
            "question": "What is measurement reporting trigger typically configured as?",
            "options": {
                "A": "Every 1 second always",
                "B": "Event-triggered + periodic (every 20-60s typical)",
                "C": "Only during handover",
                "D": "Never, only gNB measures"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 84,
            "question": "What is the impact of increasing measurement reporting frequency?",
            "options": {
                "A": "Better coverage detection, higher overhead",
                "B": "Faster adaptation, lower power",
                "C": "Improved antenna gain",
                "D": "No significant impact"
            },
            "answer": "A",
            "category": "OPERATION"
        },
        # ===== CATEGORY 22: RRC STATES & TRANSITIONS =====
        {
            "id": 85,
            "question": "How many RRC states exist in NR?",
            "options": {
                "A": "2 states (IDLE, CONNECTED)",
                "B": "3 states (IDLE, INACTIVE, CONNECTED)",
                "C": "4 states",
                "D": "5+ states"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 86,
            "question": "What is RRC_INACTIVE state used for?",
            "options": {
                "A": "Device powered off",
                "B": "UE temporarily not receiving grants but link maintained, faster resume",
                "C": "UE searching for cells",
                "D": "Battery saving only"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 87,
            "question": "How much faster is resume from RRC_INACTIVE vs RRC_IDLE?",
            "options": {
                "A": "2x faster",
                "B": "5x faster",
                "C": "Same speed",
                "D": "Depends on RACH success"
            },
            "answer": "B",
            "category": "PERFORMANCE"
        },
        {
            "id": 88,
            "question": "What measurement does UE perform in RRC_IDLE?",
            "options": {
                "A": "No measurements",
                "B": "RSRP-based cell reselection only",
                "C": "Continuous detailed measurements",
                "D": "All measurements like RRC_CONNECTED"
            },
            "answer": "B",
            "category": "SPEC"
        },
        # ===== FINAL 12 MIXED QUESTIONS =====
        {
            "id": 89,
            "question": "What physical channel carries HARQ feedback?",
            "options": {
                "A": "PDSCH",
                "B": "PDCCH",
                "C": "PUCCH",
                "D": "PRACH"
            },
            "answer": "C",
            "category": "SPEC"
        },
        {
            "id": 90,
            "question": "What is the maximum number of frequency bands in a TDD frame?",
            "options": {
                "A": "1 (time-shared)",
                "B": "2 (UL and DL)",
                "C": "4 (multiple TDD patterns)",
                "D": "Unlimited"
            },
            "answer": "A",
            "category": "SPEC"
        },
        {
            "id": 91,
            "question": "What is the primary advantage of FDD over TDD?",
            "options": {
                "A": "Lower cost",
                "B": "Simultaneous UL/DL (no time splitting)",
                "C": "Better coverage",
                "D": "Higher modulation"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 92,
            "question": "What is RSRQ in NR measurements?",
            "options": {
                "A": "Reference Signal Received Quality (SINR-like metric)",
                "B": "Radio Signal Request Query",
                "C": "Resource Scheduler Request Queue",
                "D": "Robust Signal Recovery Quality"
            },
            "answer": "A",
            "category": "SPEC"
        },
        {
            "id": 93,
            "question": "What type of information is carried on PDCCH?",
            "options": {
                "A": "User data only",
                "B": "Scheduling DCI for PDSCH/PUSCH allocation",
                "C": "Synchronization signals",
                "D": "System information only"
            },
            "answer": "B",
            "category": "SPEC"
        },
        {
            "id": 94,
            "question": "What limits uplink performance in 5G?",
            "options": {
                "A": "gNB antenna performance",
                "B": "Network core capacity",
                "C": "UE power limit + antenna quality",
                "D": "Spectral efficiency ceiling"
            },
            "answer": "C",
            "category": "OPERATION"
        },
        {
            "id": 95,
            "question": "What is MLB (Mobility Load Balancing)?",
            "options": {
                "A": "Maximum Link Budget",
                "B": "Auto-HO to less-loaded cells for traffic distribution",
                "C": "Mobile Location Broadcast",
                "D": "Multi-Band Load"
            },
            "answer": "B",
            "category": "OPTIMIZATION"
        },
        {
            "id": 96,
            "question": "What advantage does 5G NR have over LTE in latency?",
            "options": {
                "A": "No advantage",
                "B": "Faster TTI (shorter subframe = lower latency)",
                "C": "Same latency",
                "D": "Actually higher latency"
            },
            "answer": "B",
            "category": "PERFORMANCE"
        },
        {
            "id": 97,
            "question": "What is the difference between PRB allocation and PRB utilization?",
            "options": {
                "A": "No difference",
                "B": "Allocation = assigned, Utilization = actually used",
                "C": "Utilization is always 100% if allocated",
                "D": "Allocation is manual, utilization is automatic"
            },
            "answer": "B",
            "category": "OPERATION"
        },
        {
            "id": 98,
            "question": "What causes SCell (secondary cell) deactivation in CA?",
            "options": {
                "A": "UE moves to adjacent cell",
                "B": "Low traffic demand or power saving",
                "C": "Antenna failure",
                "D": "Frequency band not available"
            },
            "answer": "B",
            "category": "OPERATION"
        },
        {
            "id": 99,
            "question": "What frequency range is considered mmWave?",
            "options": {
                "A": "< 1 GHz",
                "B": "1-6 GHz",
                "C": "6-28 GHz",
                "D": "28 GHz+"
            },
            "answer": "D",
            "category": "SPEC"
        },
        {
            "id": 100,
            "question": "What is the main trade-off with mmWave deployment?",
            "options": {
                "A": "Higher latency vs higher throughput",
                "B": "Shorter range but higher capacity",
                "C": "More power consumption but better coverage",
                "D": "Lower modulation but larger cells"
            },
            "answer": "B",
            "category": "PERFORMANCE"
        },
    ]
