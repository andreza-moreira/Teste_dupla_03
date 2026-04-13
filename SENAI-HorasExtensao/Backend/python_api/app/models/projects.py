class Projeto(Base):
    __tablename__ = "projeto" 

    id_projeto: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    titulo: Mapped[str] = mapped_column(nullable=False) 
    descricao: Mapped[str] = mapped_column(nullable=True)
    horas_previstas: Mapped[int] = mapped_column(nullable=False)
    id_docente: Mapped[int] = mapped_column(ForeignKey("docente.id_docente"), nullable=False)
    id_curso: Mapped[int] = mapped_column(ForeignKey("curso.id_curso"), nullable=False)