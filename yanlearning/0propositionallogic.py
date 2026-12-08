from lnn import Proposition

Messi = Proposition("Messi")
AFC = Proposition("Argentina National Football Club(AFC)")

from lnn import Fact

Messi.add_data(Fact.TRUE)
AFC.add_data(Fact.TRUE)

from lnn import And, Fact

# Rules
BornInArgentina = Proposition("Messi is born in Argentina")
PlaysForAFC = Proposition("Messi plays for the Argentina National Football Club")
AND = And(BornInArgentina, PlaysForAFC)

# Data
PlaysForAFC.add_data(Fact.TRUE)
BornInArgentina.add_data(Fact.TRUE)

from lnn import And, Fact

# Rules
AFC = Proposition("AFC")
BornInArgentina = Proposition("Born in Argentina")
AND = And(AFC, BornInArgentina)

# Data
AFC.add_data(Fact.TRUE)
BornInArgentina.add_data(Fact.TRUE)

# Reasoning
AND.upward()
AND.print()

from lnn import Implies

# Rules
BornInArgentina = Proposition("Born in Argentina")
Speaks_Spanish = Proposition("Speaks Spanish")
IMPLIES = Implies(BornInArgentina, Speaks_Spanish)

# Data
BornInArgentina.add_data(Fact.TRUE)
IMPLIES.add_data(Fact.TRUE)

# Reasoning
IMPLIES.downward()
Speaks_Spanish.print()