# Database search strategies

Search date: 17 June 2026. Each block reproduces the query text in the original log. Apply the interface filters recorded below each stream. Search fields embedded in a query appear in the query itself. An interface field selector that was not recorded cannot be recovered from a plain-text query. A [retrospective check of the Scopus main stream](scopus-main-reconciliation.md#live-check-on-7-december-2026) tested the logged query on 7 December 2026. All counts recorded for the original search below refer to 17 June.

## Scopus · main

Platform: Scopus.com / Elsevier Scopus. Logged results: 288.

Filters as recorded: Area: Engineering, Computer science, neuroscience, and medicine
publication type: article, conference paper, review paper; English; 2010-2026; No book chapter, book series

```text
TITLE-ABS-KEY(
    (
        semg OR emg OR electromyograph* OR myoelectric*
        OR eeg OR electroencephalograph* OR eog
        OR fnirs OR nirs
        OR ultrasound OR sonomyograph*
        OR mechanomyograph* OR mmg
        OR biosignal* OR "physiological signal*" OR "biological signal*"
        OR "skin conductance" OR "pressure-related sensing"
    )
    AND
    (
        "machine learning" OR "deep learning" OR "artificial intelligence"
        OR "neural network*" OR cnn OR lstm OR gru OR transformer*
        OR "sensor fusion" OR "multimodal fusion" OR "multi-modal fusion"
        OR "data fusion" OR "feature fusion" OR "intention recognition"
        OR "motion prediction" OR "motion estimation"
        OR "adaptive computational model"
    )
    AND
    (
        "wearable robot*" OR exoskeleton* OR prosthe* OR orthos*
        OR "assistive robot*" OR "rehabilitation robot*"
        OR "robotic glove*"
    )
    AND
    (
        "human-robot interaction" OR "human robot interaction"
        OR "human-robot cooperation" OR "human robot cooperation"
        OR "shared control" OR "assist-as-needed"
        OR "adaptive assistance" OR "intention-aware"
        OR "user-adaptive" OR "natural control"
        OR "volitional control" OR "closed-loop control"
    )
)
AND NOT TITLE-ABS-KEY(
    (
        "patient training" OR "muscle training" OR "exercise training"
        OR "motor training" OR "practice protocol" OR "training protocol"
        OR "rehabilitation protocol" OR "therapy protocol"
    )
    OR
    (
        ("soft robot*" W/3 design)
        OR ("soft robot*" W/3 manufactur*)
        OR ("soft robot*" W/3 fabrication)
        OR ("soft robot*" W/3 material*)
        OR ("soft robot*" W/3 structure*)
        OR ("soft robot*" W/3 actuator*)
        OR ("soft robotics" W/3 design)
        OR ("soft robotics" W/3 manufactur*)
        OR ("soft robotics" W/3 fabrication)
        OR ("soft robotics" W/3 material*)
        OR ("soft actuator*" W/3 design)
        OR ("soft actuator*" W/3 manufactur*)
        OR ("soft actuator*" W/3 fabrication)
        OR ("soft actuator*" W/3 material*)
        OR ("pneumatic actuator*" W/3 design)
        OR ("pneumatic actuator*" W/3 manufactur*)
        OR ("pneumatic actuator*" W/3 fabrication)
        OR ("pneumatic actuator*" W/3 material*)
        OR ("silicone actuator*" W/3 design)
        OR ("silicone actuator*" W/3 fabrication)
        OR ("elastomer actuator*" W/3 design)
        OR ("elastomer actuator*" W/3 fabrication)
    )
    OR
    (
        (prosthe* W/3 design)
        OR (prosthe* W/3 manufactur*)
        OR (prosthe* W/3 fabrication)
        OR (prosthe* W/3 material*)
        OR (prosthe* W/3 structure*)
        OR (prosthe* W/3 mechanism*)
        OR (prosthe* W/3 "3d print*")
        OR (prosthe* W/3 "3-d print*")
        OR ("prosthetic arm*" W/3 design)
        OR ("prosthetic arm*" W/3 manufactur*)
        OR ("prosthetic arm*" W/3 fabrication)
        OR ("prosthetic arm*" W/3 material*)
        OR ("prosthetic arm*" W/3 structure*)
        OR ("prosthetic limb*" W/3 design)
        OR ("prosthetic limb*" W/3 manufactur*)
        OR ("prosthetic limb*" W/3 fabrication)
        OR ("prosthetic limb*" W/3 material*)
        OR ("artificial limb*" W/3 design)
        OR ("artificial limb*" W/3 manufactur*)
        OR ("artificial limb*" W/3 fabrication)
        OR ("artificial limb*" W/3 material*)
        OR ("artificial limb*" W/3 structure*)
        OR ("artificial limb*" W/3 mechanism*)
    )
    OR
    (
        ("exoskeleton*" W/3 design)
        OR ("exoskeleton*" W/3 manufactur*)
        OR ("exoskeleton*" W/3 fabrication)
        OR ("exoskeleton*" W/3 material*)
        OR ("exoskeleton*" W/3 structure*)
        OR ("exoskeleton*" W/3 mechanism*)
        OR ("exoskeleton device*" W/3 design)
        OR ("exoskeleton device*" W/3 manufactur*)
        OR ("exoskeleton device*" W/3 fabrication)
        OR ("wearable robot*" W/3 design)
        OR ("wearable robot*" W/3 manufactur*)
        OR ("wearable robot*" W/3 fabrication)
        OR ("mechanical design" W/3 exoskeleton*)
    )
    OR
    (
        "3d print*" OR "3-d print*" OR "additive manufacturing"
        OR fabrication OR manufactur*
        OR "injection molding" OR "moulding" OR "molding"
        OR "laser cutting" OR "cast molding" OR "casting"
        OR "material characterization" OR "mechanical characterization"
        OR "tensile test*" OR "fatigue test*"
        OR "finite element analysis" OR "finite element method"
        OR "structural analysis"
        OR "topology optimization"
        OR "mechanical property" OR "mechanical properties"
        OR "tpu" OR "thermoplastic polyurethane"
        OR "pla" OR "polylactic acid"
        OR "pdms" OR "silicone rubber"
        OR elastomer* OR hydrogel* OR "shape memory alloy*"
        OR "carbon fiber" OR "glass fiber"
        OR "composite material*" OR "smart material*"
    )
    OR
    (
        fpga OR dsp OR "digital signal processor*"
        OR "embedded system*" OR "embedded processor*"
        OR microcontroller*
        OR ("circuit" W/3 design)
        OR "circuit design"
        OR ("electronic module*" W/5 design)
        OR ("hardware module*" W/5 design)
        OR "hardware module*"
        OR pcb OR "printed circuit board"
        OR ("electrical" W/3 design)
        OR "electrical design"
        OR ("modular" W/3 design)
        OR "modular design"
    )
    OR
    (
        invasive OR intracortical
        OR "brain implant*" OR "neural implant*"
        OR "implanted electrode*" OR "implantable electrode*"
        OR "implanted sensor*" OR "implantable sensor*"
        OR "invasive bci" OR "invasive brain-computer interface"
        OR electrocorticography OR ecog
        OR "nerve cuff*" OR "peripheral nerve interface"
        OR "intraneural electrode*" OR "microelectrode array*"
        OR "deep brain stimulation" OR "spinal cord stimulation"
        OR "implanted stimulator*" OR "implantable stimulator*"
    )
    OR
    (
        "neuromorphic processor*" OR "neuromorphic chip*"
        OR "neuromorphic hardware" OR "neuromorphic computing"
        OR "low-power computing" OR "low power computing"
        OR "low-power processor*" OR "low power processor*"
        OR "energy-efficient computing" OR "energy efficient computing"
        OR "hardware accelerator*" OR "edge accelerator*"
        OR "edge processor*"
        OR ("spiking neural network*" W/5 hardware)
        OR ("spiking neural network*" W/5 chip)
        OR ("spiking neural network*" W/5 processor)
        OR ("spiking neural network*" W/5 accelerator)
    )
)AND PUBYEAR > 2009
AND PUBYEAR < 2027
AND LIMIT-TO(LANGUAGE, "English")
```

## Scopus · S1

Platform: Scopus.com / Elsevier Scopus. Logged results: 1080.

Filters as recorded: Area: Engineering, Computer science, neuroscience, and medicine
publication type: article, conference paper, review paper; English; 2010-2026; No book chapter, book series

```text
TITLE-ABS-KEY(
(emg OR semg OR electromyograph* OR myoelectric*)
AND
(prosthe* OR "prosthetic hand*" OR "prosthetic limb*" OR "bionic hand*")
AND
(control OR "intention recognition" OR "motion prediction"
OR classification OR "machine learning" OR "deep learning"
OR "neural network*" OR "pattern recognition"))
AND
TITLE(exoskeleton* OR prosthe* OR orthos* OR "wearable robot*" OR "robotic glove*")
AND NOT TITLE-ABS-KEY(
 (
        "patient training" OR "muscle training" OR "exercise training"
        OR "motor training" OR "practice protocol" OR "training protocol"
        OR "rehabilitation protocol" OR "therapy protocol"
    )
    OR
    (
        ("soft robot*" W/3 design)
        OR ("soft robot*" W/3 manufactur*)
        OR ("soft robot*" W/3 fabrication)
        OR ("soft robot*" W/3 material*)
        OR ("soft robot*" W/3 structure*)
        OR ("soft robot*" W/3 actuator*)
        OR ("soft robotics" W/3 design)
        OR ("soft robotics" W/3 manufactur*)
        OR ("soft robotics" W/3 fabrication)
        OR ("soft robotics" W/3 material*)
        OR ("soft actuator*" W/3 design)
        OR ("soft actuator*" W/3 manufactur*)
        OR ("soft actuator*" W/3 fabrication)
        OR ("soft actuator*" W/3 material*)
        OR ("pneumatic actuator*" W/3 design)
        OR ("pneumatic actuator*" W/3 manufactur*)
        OR ("pneumatic actuator*" W/3 fabrication)
        OR ("pneumatic actuator*" W/3 material*)
        OR ("silicone actuator*" W/3 design)
        OR ("silicone actuator*" W/3 fabrication)
        OR ("elastomer actuator*" W/3 design)
        OR ("elastomer actuator*" W/3 fabrication)
    )
    OR
    (
        (prosthe* W/3 design)
        OR (prosthe* W/3 manufactur*)
        OR (prosthe* W/3 fabrication)
        OR (prosthe* W/3 material*)
        OR (prosthe* W/3 structure*)
        OR (prosthe* W/3 mechanism*)
        OR (prosthe* W/3 "3d print*")
        OR (prosthe* W/3 "3-d print*")
        OR ("prosthetic arm*" W/3 design)
        OR ("prosthetic arm*" W/3 manufactur*)
        OR ("prosthetic arm*" W/3 fabrication)
        OR ("prosthetic arm*" W/3 material*)
        OR ("prosthetic arm*" W/3 structure*)
        OR ("prosthetic limb*" W/3 design)
        OR ("prosthetic limb*" W/3 manufactur*)
        OR ("prosthetic limb*" W/3 fabrication)
        OR ("prosthetic limb*" W/3 material*)
        OR ("artificial limb*" W/3 design)
        OR ("artificial limb*" W/3 manufactur*)
        OR ("artificial limb*" W/3 fabrication)
        OR ("artificial limb*" W/3 material*)
        OR ("artificial limb*" W/3 structure*)
        OR ("artificial limb*" W/3 mechanism*)
    )
    OR
    (
        ("exoskeleton*" W/3 design)
        OR ("exoskeleton*" W/3 manufactur*)
        OR ("exoskeleton*" W/3 fabrication)
        OR ("exoskeleton*" W/3 material*)
        OR ("exoskeleton*" W/3 structure*)
        OR ("exoskeleton*" W/3 mechanism*)
        OR ("exoskeleton device*" W/3 design)
        OR ("exoskeleton device*" W/3 manufactur*)
        OR ("exoskeleton device*" W/3 fabrication)
        OR ("wearable robot*" W/3 design)
        OR ("wearable robot*" W/3 manufactur*)
        OR ("wearable robot*" W/3 fabrication)
        OR ("mechanical design" W/3 exoskeleton*)
    )
    OR
    (
        "3d print*" OR "3-d print*" OR "additive manufacturing"
        OR fabrication OR manufactur*
        OR "injection molding" OR "moulding" OR "molding"
        OR "laser cutting" OR "cast molding" OR "casting"
        OR "material characterization" OR "mechanical characterization"
        OR "tensile test*" OR "fatigue test*"
        OR "finite element analysis" OR "finite element method"
        OR "structural analysis"
        OR "topology optimization"
        OR "mechanical property" OR "mechanical properties"
        OR "tpu" OR "thermoplastic polyurethane"
        OR "pla" OR "polylactic acid"
        OR "pdms" OR "silicone rubber"
        OR elastomer* OR hydrogel* OR "shape memory alloy*"
        OR "carbon fiber" OR "glass fiber"
        OR "composite material*" OR "smart material*"
    )
    OR
    (
        fpga OR dsp OR "digital signal processor*"
        OR "embedded system*" OR "embedded processor*"
        OR microcontroller*
        OR ("circuit" W/3 design)
        OR "circuit design"
        OR ("electronic module*" W/5 design)
        OR ("hardware module*" W/5 design)
        OR "hardware module*"
        OR pcb OR "printed circuit board"
        OR ("electrical" W/3 design)
        OR "electrical design"
        OR ("modular" W/3 design)
        OR "modular design"
    )
    OR
    (
        invasive OR intracortical
        OR "brain implant*" OR "neural implant*"
        OR "implanted electrode*" OR "implantable electrode*"
        OR "implanted sensor*" OR "implantable sensor*"
        OR "invasive bci" OR "invasive brain-computer interface"
        OR electrocorticography OR ecog
        OR "nerve cuff*" OR "peripheral nerve interface"
        OR "intraneural electrode*" OR "microelectrode array*"
        OR "deep brain stimulation" OR "spinal cord stimulation"
        OR "implanted stimulator*" OR "implantable stimulator*"
    )
    OR
    (
        "neuromorphic processor*" OR "neuromorphic chip*"
        OR "neuromorphic hardware" OR "neuromorphic computing"
        OR "low-power computing" OR "low power computing"
        OR "low-power processor*" OR "low power processor*"
        OR "energy-efficient computing" OR "energy efficient computing"
        OR "hardware accelerator*" OR "edge accelerator*"
        OR "edge processor*"
        OR ("spiking neural network*" W/5 hardware)
        OR ("spiking neural network*" W/5 chip)
        OR ("spiking neural network*" W/5 processor)
        OR ("spiking neural network*" W/5 accelerator)
    )
)AND PUBYEAR > 2009
AND PUBYEAR < 2027
AND LIMIT-TO(LANGUAGE, "English")
```

## Scopus · S2

Platform: Scopus.com / Elsevier Scopus. Logged results: 172.

Filters as recorded: Area: Engineering, Computer science, neuroscience, and medicine
publication type: article, conference paper, review paper; English; 2010-2026; No book chapter, book series

```text
TITLE-ABS-KEY(
    (   "sensor fusion" OR "multimodal fusion" OR "multi-modal fusion"
        OR "data fusion" OR "feature fusion" OR "information fusion"
        OR "decision fusion" OR "attention fusion" )
    AND
    (   exoskeleton* OR prosthe* OR orthos* OR "wearable robot*"
        OR "robotic glove*" OR "assistive robot*" )
AND (
emg OR semg OR eeg OR fnirs OR ultrasound OR biosignal* OR "physiological signal*"
))
AND NOT TITLE-ABS-KEY(
 (
        "patient training" OR "muscle training" OR "exercise training"
        OR "motor training" OR "practice protocol" OR "training protocol"
        OR "rehabilitation protocol" OR "therapy protocol"
    )
    OR
    (
        ("soft robot*" W/3 design)
        OR ("soft robot*" W/3 manufactur*)
        OR ("soft robot*" W/3 fabrication)
        OR ("soft robot*" W/3 material*)
        OR ("soft robot*" W/3 structure*)
        OR ("soft robot*" W/3 actuator*)
        OR ("soft robotics" W/3 design)
        OR ("soft robotics" W/3 manufactur*)
        OR ("soft robotics" W/3 fabrication)
        OR ("soft robotics" W/3 material*)
        OR ("soft actuator*" W/3 design)
        OR ("soft actuator*" W/3 manufactur*)
        OR ("soft actuator*" W/3 fabrication)
        OR ("soft actuator*" W/3 material*)
        OR ("pneumatic actuator*" W/3 design)
        OR ("pneumatic actuator*" W/3 manufactur*)
        OR ("pneumatic actuator*" W/3 fabrication)
        OR ("pneumatic actuator*" W/3 material*)
        OR ("silicone actuator*" W/3 design)
        OR ("silicone actuator*" W/3 fabrication)
        OR ("elastomer actuator*" W/3 design)
        OR ("elastomer actuator*" W/3 fabrication)
    )
    OR
    (
        (prosthe* W/3 design)
        OR (prosthe* W/3 manufactur*)
        OR (prosthe* W/3 fabrication)
        OR (prosthe* W/3 material*)
        OR (prosthe* W/3 structure*)
        OR (prosthe* W/3 mechanism*)
        OR (prosthe* W/3 "3d print*")
        OR (prosthe* W/3 "3-d print*")
        OR ("prosthetic arm*" W/3 design)
        OR ("prosthetic arm*" W/3 manufactur*)
        OR ("prosthetic arm*" W/3 fabrication)
        OR ("prosthetic arm*" W/3 material*)
        OR ("prosthetic arm*" W/3 structure*)
        OR ("prosthetic limb*" W/3 design)
        OR ("prosthetic limb*" W/3 manufactur*)
        OR ("prosthetic limb*" W/3 fabrication)
        OR ("prosthetic limb*" W/3 material*)
        OR ("artificial limb*" W/3 design)
        OR ("artificial limb*" W/3 manufactur*)
        OR ("artificial limb*" W/3 fabrication)
        OR ("artificial limb*" W/3 material*)
        OR ("artificial limb*" W/3 structure*)
        OR ("artificial limb*" W/3 mechanism*)
    )
    OR
    (
        ("exoskeleton*" W/3 design)
        OR ("exoskeleton*" W/3 manufactur*)
        OR ("exoskeleton*" W/3 fabrication)
        OR ("exoskeleton*" W/3 material*)
        OR ("exoskeleton*" W/3 structure*)
        OR ("exoskeleton*" W/3 mechanism*)
        OR ("exoskeleton device*" W/3 design)
        OR ("exoskeleton device*" W/3 manufactur*)
        OR ("exoskeleton device*" W/3 fabrication)
        OR ("wearable robot*" W/3 design)
        OR ("wearable robot*" W/3 manufactur*)
        OR ("wearable robot*" W/3 fabrication)
        OR ("mechanical design" W/3 exoskeleton*)
    )
    OR
    (
        "3d print*" OR "3-d print*" OR "additive manufacturing"
        OR fabrication OR manufactur*
        OR "injection molding" OR "moulding" OR "molding"
        OR "laser cutting" OR "cast molding" OR "casting"
        OR "material characterization" OR "mechanical characterization"
        OR "tensile test*" OR "fatigue test*"
        OR "finite element analysis" OR "finite element method"
        OR "structural analysis"
        OR "topology optimization"
        OR "mechanical property" OR "mechanical properties"
        OR "tpu" OR "thermoplastic polyurethane"
        OR "pla" OR "polylactic acid"
        OR "pdms" OR "silicone rubber"
        OR elastomer* OR hydrogel* OR "shape memory alloy*"
        OR "carbon fiber" OR "glass fiber"
        OR "composite material*" OR "smart material*"
    )
    OR
    (
        fpga OR dsp OR "digital signal processor*"
        OR "embedded system*" OR "embedded processor*"
        OR microcontroller*
        OR ("circuit" W/3 design)
        OR "circuit design"
        OR ("electronic module*" W/5 design)
        OR ("hardware module*" W/5 design)
        OR "hardware module*"
        OR pcb OR "printed circuit board"
        OR ("electrical" W/3 design)
        OR "electrical design"
        OR ("modular" W/3 design)
        OR "modular design"
    )
    OR
    (
        invasive OR intracortical
        OR "brain implant*" OR "neural implant*"
        OR "implanted electrode*" OR "implantable electrode*"
        OR "implanted sensor*" OR "implantable sensor*"
        OR "invasive bci" OR "invasive brain-computer interface"
        OR electrocorticography OR ecog
        OR "nerve cuff*" OR "peripheral nerve interface"
        OR "intraneural electrode*" OR "microelectrode array*"
        OR "deep brain stimulation" OR "spinal cord stimulation"
        OR "implanted stimulator*" OR "implantable stimulator*"
    )
    OR
    (
        "neuromorphic processor*" OR "neuromorphic chip*"
        OR "neuromorphic hardware" OR "neuromorphic computing"
        OR "low-power computing" OR "low power computing"
        OR "low-power processor*" OR "low power processor*"
        OR "energy-efficient computing" OR "energy efficient computing"
        OR "hardware accelerator*" OR "edge accelerator*"
        OR "edge processor*"
        OR ("spiking neural network*" W/5 hardware)
        OR ("spiking neural network*" W/5 chip)
        OR ("spiking neural network*" W/5 processor)
        OR ("spiking neural network*" W/5 accelerator)
    )
)AND PUBYEAR > 2009
AND PUBYEAR < 2027
AND LIMIT-TO(LANGUAGE, "English")
```

## Scopus · S3

Platform: Scopus.com / Elsevier Scopus. Logged results: 754.

Filters as recorded: Area: Engineering, Computer science, neuroscience, and medicine
publication type: article, conference paper, review paper; English; 2010-2026; No book chapter, book series

```text
TITLE-ABS-KEY(
    (
        emg OR semg OR eeg OR fnirs OR ultrasound OR sonomyograph* OR mmg
    )
    AND
    (
        exoskeleton* OR orthos* OR "wearable robot*" OR "robotic exoskeleton*"
    )
    AND
    (
        control OR assistance OR prediction OR estimation
        OR "joint angle*" OR torque OR "motion intention"
        OR "gait phase" OR "locomotion mode"
)
)
AND TITLE(
exoskeleton* OR orthos* OR "wearable robot*"
)
AND NOT TITLE-ABS-KEY(
 (
        "patient training" OR "muscle training" OR "exercise training"
        OR "motor training" OR "practice protocol" OR "training protocol"
        OR "rehabilitation protocol" OR "therapy protocol"
    )
    OR
    (
        ("soft robot*" W/3 design)
        OR ("soft robot*" W/3 manufactur*)
        OR ("soft robot*" W/3 fabrication)
        OR ("soft robot*" W/3 material*)
        OR ("soft robot*" W/3 structure*)
        OR ("soft robot*" W/3 actuator*)
        OR ("soft robotics" W/3 design)
        OR ("soft robotics" W/3 manufactur*)
        OR ("soft robotics" W/3 fabrication)
        OR ("soft robotics" W/3 material*)
        OR ("soft actuator*" W/3 design)
        OR ("soft actuator*" W/3 manufactur*)
        OR ("soft actuator*" W/3 fabrication)
        OR ("soft actuator*" W/3 material*)
        OR ("pneumatic actuator*" W/3 design)
        OR ("pneumatic actuator*" W/3 manufactur*)
        OR ("pneumatic actuator*" W/3 fabrication)
        OR ("pneumatic actuator*" W/3 material*)
        OR ("silicone actuator*" W/3 design)
        OR ("silicone actuator*" W/3 fabrication)
        OR ("elastomer actuator*" W/3 design)
        OR ("elastomer actuator*" W/3 fabrication)
    )
    OR
    (
        (prosthe* W/3 design)
        OR (prosthe* W/3 manufactur*)
        OR (prosthe* W/3 fabrication)
        OR (prosthe* W/3 material*)
        OR (prosthe* W/3 structure*)
        OR (prosthe* W/3 mechanism*)
        OR (prosthe* W/3 "3d print*")
        OR (prosthe* W/3 "3-d print*")
        OR ("prosthetic arm*" W/3 design)
        OR ("prosthetic arm*" W/3 manufactur*)
        OR ("prosthetic arm*" W/3 fabrication)
        OR ("prosthetic arm*" W/3 material*)
        OR ("prosthetic arm*" W/3 structure*)
        OR ("prosthetic limb*" W/3 design)
        OR ("prosthetic limb*" W/3 manufactur*)
        OR ("prosthetic limb*" W/3 fabrication)
        OR ("prosthetic limb*" W/3 material*)
        OR ("artificial limb*" W/3 design)
        OR ("artificial limb*" W/3 manufactur*)
        OR ("artificial limb*" W/3 fabrication)
        OR ("artificial limb*" W/3 material*)
        OR ("artificial limb*" W/3 structure*)
        OR ("artificial limb*" W/3 mechanism*)
    )
    OR
    (
        ("exoskeleton*" W/3 design)
        OR ("exoskeleton*" W/3 manufactur*)
        OR ("exoskeleton*" W/3 fabrication)
        OR ("exoskeleton*" W/3 material*)
        OR ("exoskeleton*" W/3 structure*)
        OR ("exoskeleton*" W/3 mechanism*)
        OR ("exoskeleton device*" W/3 design)
        OR ("exoskeleton device*" W/3 manufactur*)
        OR ("exoskeleton device*" W/3 fabrication)
        OR ("wearable robot*" W/3 design)
        OR ("wearable robot*" W/3 manufactur*)
        OR ("wearable robot*" W/3 fabrication)
        OR ("mechanical design" W/3 exoskeleton*)
    )
    OR
    (
        "3d print*" OR "3-d print*" OR "additive manufacturing"
        OR fabrication OR manufactur*
        OR "injection molding" OR "moulding" OR "molding"
        OR "laser cutting" OR "cast molding" OR "casting"
        OR "material characterization" OR "mechanical characterization"
        OR "tensile test*" OR "fatigue test*"
        OR "finite element analysis" OR "finite element method"
        OR "structural analysis"
        OR "topology optimization"
        OR "mechanical property" OR "mechanical properties"
        OR "tpu" OR "thermoplastic polyurethane"
        OR "pla" OR "polylactic acid"
        OR "pdms" OR "silicone rubber"
        OR elastomer* OR hydrogel* OR "shape memory alloy*"
        OR "carbon fiber" OR "glass fiber"
        OR "composite material*" OR "smart material*"
    )
    OR
    (
        fpga OR dsp OR "digital signal processor*"
        OR "embedded system*" OR "embedded processor*"
        OR microcontroller*
        OR ("circuit" W/3 design)
        OR "circuit design"
        OR ("electronic module*" W/5 design)
        OR ("hardware module*" W/5 design)
        OR "hardware module*"
        OR pcb OR "printed circuit board"
        OR ("electrical" W/3 design)
        OR "electrical design"
        OR ("modular" W/3 design)
        OR "modular design"
    )
    OR
    (
        invasive OR intracortical
        OR "brain implant*" OR "neural implant*"
        OR "implanted electrode*" OR "implantable electrode*"
        OR "implanted sensor*" OR "implantable sensor*"
        OR "invasive bci" OR "invasive brain-computer interface"
        OR electrocorticography OR ecog
        OR "nerve cuff*" OR "peripheral nerve interface"
        OR "intraneural electrode*" OR "microelectrode array*"
        OR "deep brain stimulation" OR "spinal cord stimulation"
        OR "implanted stimulator*" OR "implantable stimulator*"
    )
    OR
    (
        "neuromorphic processor*" OR "neuromorphic chip*"
        OR "neuromorphic hardware" OR "neuromorphic computing"
        OR "low-power computing" OR "low power computing"
        OR "low-power processor*" OR "low power processor*"
        OR "energy-efficient computing" OR "energy efficient computing"
        OR "hardware accelerator*" OR "edge accelerator*"
        OR "edge processor*"
        OR ("spiking neural network*" W/5 hardware)
        OR ("spiking neural network*" W/5 chip)
        OR ("spiking neural network*" W/5 processor)
        OR ("spiking neural network*" W/5 accelerator)
    )
)AND PUBYEAR > 2009
AND PUBYEAR < 2027
AND LIMIT-TO(LANGUAGE, "English")
```

## IEEE Xplore · Q1

Platform: https://ieeexplore.ieee.org/search/advanced. Logged results: 444.

Filters as recorded: conference, journal; 2010-2026;

```text
("emg" OR "semg" OR "myoelectric")
AND
("exoskeleton" OR "orthosis" OR "robotic glove")
AND
("machine learning" OR "deep learning" OR "neural network" OR "intention recognition" OR "motion prediction")
```

## IEEE Xplore · Q21-Q23

Platform: https://ieeexplore.ieee.org/search/advanced. Logged results: 1879.

Filters as recorded: conference, journal; 2010-2026;

```text
("emg" OR "semg" OR "myoelectric")
AND
("prosthesis" OR "prosthetic hand" OR "artificial limb")
AND
("control" OR "pattern recognition" OR "machine learning" OR "deep learning" OR "neural network")
```

## IEEE Xplore · Q3

Platform: https://ieeexplore.ieee.org/search/advanced. Logged results: 23.

Filters as recorded: conference, journal; 2010-2026;

```text
("eeg" OR "fnirs" OR "nirs" OR "brain-computer interface")
AND
("exoskeleton" OR "wearable robot" OR "orthosis")
AND
("intention recognition" OR "shared control" OR "adaptive assistance" OR "closed-loop control")
```

## IEEE Xplore · Q4

Platform: https://ieeexplore.ieee.org/search/advanced. Logged results: 122.

Filters as recorded: conference, journal; 2010-2026;

```text
("ultrasound" OR "sonomyography" OR "mechanomyography" OR "mmg")
AND
("prosthesis" OR "exoskeleton" OR "wearable robot")
AND
("control" OR "prediction" OR "estimation" OR "machine learning")
```

## IEEE Xplore · Q5

Platform: https://ieeexplore.ieee.org/search/advanced. Logged results: 139.

Filters as recorded: conference, journal; 2010-2026;

```text
("sensor fusion" OR "multimodal fusion" OR "data fusion" OR "feature fusion")
AND
("exoskeleton" OR "prosthesis" OR "wearable robot" OR "robotic glove")
AND
("control" OR "intention recognition" OR "motion prediction" OR "adaptive assistance")
```

## IEEE Xplore · Q6

Platform: https://ieeexplore.ieee.org/search/advanced. Logged results: 147.

Filters as recorded: conference, journal; 2010-2026;

```text
("assist-as-needed" OR "shared control" OR "adaptive assistance" OR "human-robot interaction")
AND
("exoskeleton" OR "orthosis" OR "wearable robot" OR "robotic glove")
AND
("emg" OR "eeg" OR "sensor fusion" OR "machine learning")
```

## PubMed · main

Platform: https://pubmed.ncbi.nlm.nih.gov/advanced/. Logged results: 443.

Filters as recorded: conference, journal; 2010-2026; avaliabillity full text; english; humans;

```text
( ( semg[Title/Abstract] OR emg[Title/Abstract] OR electromyograph*[Title/Abstract] OR myoelectric*[Title/Abstract] OR eeg[Title/Abstract] OR electroencephalograph*[Title/Abstract] OR eog[Title/Abstract] OR fnirs[Title/Abstract] OR nirs[Title/Abstract] OR ultrasound[Title/Abstract] OR sonomyograph*[Title/Abstract] OR mechanomyograph*[Title/Abstract] OR mmg[Title/Abstract] OR biosignal*[Title/Abstract] OR "physiological signal*"[Title/Abstract] OR "biological signal*"[Title/Abstract] OR "skin conductance"[Title/Abstract] OR "Electromyography"[MeSH Terms] OR "Electroencephalography"[MeSH Terms] OR "Ultrasonography"[MeSH Terms] OR "Galvanic Skin Response"[MeSH Terms] ) AND ( "machine learning"[Title/Abstract] OR "deep learning"[Title/Abstract] OR "artificial intelligence"[Title/Abstract] OR "neural network*"[Title/Abstract] OR cnn[Title/Abstract] OR lstm[Title/Abstract] OR gru[Title/Abstract] OR transformer*[Title/Abstract] OR "sensor fusion"[Title/Abstract] OR "multimodal fusion"[Title/Abstract] OR "multi-modal fusion"[Title/Abstract] OR "data fusion"[Title/Abstract] OR "feature fusion"[Title/Abstract] OR "intention recognition"[Title/Abstract] OR "motion prediction"[Title/Abstract] OR "motion estimation"[Title/Abstract] OR "Artificial Intelligence"[MeSH Terms] OR "Machine Learning"[MeSH Terms] OR "Deep Learning"[MeSH Terms] ) AND ( exoskeleton*[Title/Abstract] OR prosthe*[Title/Abstract] OR orthos*[Title/Abstract] OR "wearable robot*"[Title/Abstract] OR "assistive robot*"[Title/Abstract] OR "rehabilitation robot*"[Title/Abstract] OR "robotic glove*"[Title/Abstract] OR "artificial limb*"[Title/Abstract] OR "Exoskeleton Device"[MeSH Terms] OR "Artificial Limbs"[MeSH Terms] OR "Robotics"[MeSH Terms] OR "Self-Help Devices"[MeSH Terms] ) AND ( control[Title/Abstract] OR "shared control"[Title/Abstract] OR "assist-as-needed"[Title/Abstract] OR "adaptive assistance"[Title/Abstract] OR "intention-aware"[Title/Abstract] OR "user-adaptive"[Title/Abstract] OR "natural control"[Title/Abstract] OR "volitional control"[Title/Abstract] OR "closed-loop control"[Title/Abstract] OR "human-robot interaction"[Title/Abstract] OR "human robot interaction"[Title/Abstract] OR "human-robot cooperation"[Title/Abstract] OR "motion intention"[Title/Abstract] OR "motor intention"[Title/Abstract] ) ) NOT ( "patient training"[Title/Abstract] OR "muscle training"[Title/Abstract] OR "exercise training"[Title/Abstract] OR "training protocol"[Title/Abstract] OR "rehabilitation protocol"[Title/Abstract] OR "therapy protocol"[Title/Abstract] OR "3d print*"[Title/Abstract] OR "3-d print*"[Title/Abstract] OR "additive manufacturing"[Title/Abstract] OR fabrication[Title/Abstract] OR manufactur*[Title/Abstract] OR "material characterization"[Title/Abstract] OR "mechanical characterization"[Title/Abstract] OR "finite element analysis"[Title/Abstract] OR "finite element method"[Title/Abstract] OR "structural analysis"[Title/Abstract] OR "topology optimization"[Title/Abstract] OR tpu[Title/Abstract] OR pla[Title/Abstract] OR pdms[Title/Abstract] OR "thermoplastic polyurethane"[Title/Abstract] OR "polylactic acid"[Title/Abstract] OR fpga[Title/Abstract] OR dsp[Title/Abstract] OR "embedded system*"[Title/Abstract] OR microcontroller*[Title/Abstract] OR invasive[Title/Abstract] OR intracortical[Title/Abstract] OR "brain implant*"[Title/Abstract] OR "neural implant*"[Title/Abstract] OR "implanted electrode*"[Title/Abstract] OR "implantable electrode*"[Title/Abstract] OR "invasive bci"[Title/Abstract] OR electrocorticography[Title/Abstract] OR ecog[Title/Abstract] OR "nerve cuff*"[Title/Abstract] OR "intraneural electrode*"[Title/Abstract] OR "microelectrode array*"[Title/Abstract] OR "deep brain stimulation"[Title/Abstract] OR "spinal cord stimulation"[Title/Abstract] OR "neuromorphic processor*"[Title/Abstract] OR "neuromorphic chip*"[Title/Abstract] OR "neuromorphic hardware"[Title/Abstract] OR "low-power computing"[Title/Abstract] OR "hardware accelerator*"[Title/Abstract] ) AND ( 2010:2026[pdat] ) AND ( english[Language] )
```

## PubMed · S1

Platform: https://pubmed.ncbi.nlm.nih.gov/advanced/. Logged results: 267.

Filters as recorded: conference, journal; 2010-2026; avaliabillity full text; english; humans;

```text
(
    (emg[Title/Abstract] OR semg[Title/Abstract] OR myoelectric*[Title/Abstract] OR "Electromyography"[MeSH Terms])
    AND
    (exoskeleton*[Title/Abstract] OR orthos*[Title/Abstract] OR "robotic glove*"[Title/Abstract] OR "Exoskeleton Device"[MeSH Terms])
    AND
    (control[Title/Abstract] OR assistance[Title/Abstract] OR "intention recognition"[Title/Abstract] OR "motion prediction"[Title/Abstract] OR "machine learning"[Title/Abstract])
)
AND 2010:2026[pdat]
AND english[Language]
```

## PubMed · S2

Platform: https://pubmed.ncbi.nlm.nih.gov/advanced/. Logged results: 477.

Filters as recorded: conference, journal; 2010-2026; avaliabillity full text; english; humans;

```text
(
    (emg[Title/Abstract] OR semg[Title/Abstract] OR myoelectric*[Title/Abstract] OR "Electromyography"[MeSH Terms])
    AND
    (prosthe*[Title/Abstract] OR "artificial limb*"[Title/Abstract] OR "Artificial Limbs"[MeSH Terms])
    AND
    (control[Title/Abstract] OR "pattern recognition"[Title/Abstract] OR "machine learning"[Title/Abstract] OR "deep learning"[Title/Abstract] OR "neural network*"[Title/Abstract])
)
AND 2010:2026[pdat]
AND english[Language]
```

## PubMed · S3

Platform: https://pubmed.ncbi.nlm.nih.gov/advanced/. Logged results: 71.

Filters as recorded: conference, journal; 2010-2026; avaliabillity full text; english; humans;

```text
(
    (eeg[Title/Abstract] OR electroencephalograph*[Title/Abstract] OR fnirs[Title/Abstract] OR nirs[Title/Abstract] OR "brain-computer interface"[Title/Abstract] OR "Electroencephalography"[MeSH Terms])
    AND
    (exoskeleton*[Title/Abstract] OR orthos*[Title/Abstract] OR "wearable robot*"[Title/Abstract] OR "Exoskeleton Device"[MeSH Terms])
    AND
    (control[Title/Abstract] OR "intention recognition"[Title/Abstract] OR "shared control"[Title/Abstract] OR "closed-loop control"[Title/Abstract])
)
AND 2010:2026[pdat]
AND english[Language]
```

## PubMed · S4

Platform: https://pubmed.ncbi.nlm.nih.gov/advanced/. Logged results: 128.

Filters as recorded: conference, journal; 2010-2026; avaliabillity full text; english; humans;

```text
(
    (ultrasound[Title/Abstract] OR sonomyograph*[Title/Abstract] OR mechanomyograph*[Title/Abstract] OR mmg[Title/Abstract] OR "Ultrasonography"[MeSH Terms])
    AND
    (prosthe*[Title/Abstract] OR exoskeleton*[Title/Abstract] OR orthos*[Title/Abstract] OR "wearable robot*"[Title/Abstract] OR "artificial limb*"[Title/Abstract])
    AND
    (control[Title/Abstract] OR prediction[Title/Abstract] OR estimation[Title/Abstract] OR "machine learning"[Title/Abstract] OR "deep learning"[Title/Abstract])
)
AND 2010:2026[pdat]
AND english[Language]
```
