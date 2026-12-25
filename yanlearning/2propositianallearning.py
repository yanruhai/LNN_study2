from lnn import Propositions, And, Fact

# Rules
A, B, C, D, E = Propositions("A", "B", "C", "D", "E")
AND = And(A, B, C, D, E)


# Data
A.add_data(Fact.TRUE)
B.add_data(Fact.FALSE)
C.add_data(Fact.TRUE)
D.add_data(Fact.FALSE)
E.add_data(Fact.TRUE)
AND.add_data(Fact.TRUE)

from lnn import Model, Loss, Direction

# Knowledge
model = Model()
model.add_knowledge(AND)

# Reasoning
model.infer()
#会在模型管理的知识库上循环执行向上和向下的边界传播与聚合，直到上下界变化收敛（或达到预设步数上限）后停下来
AND.print()

# Training
model.train(direction=Direction.UPWARD, losses=[Loss.CONTRADICTION])
AND.print(params=True)
