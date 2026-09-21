def project_to_dict(project):
    return {
        "id": project.id,
        "title": project.title,
        "domain": project.domain,
        "status": project.status,
        "progress": project.progress,
        "question": project.question,
        "createdAt": project.created_at,
        "updatedAt": project.updated_at,
    }


def paper_to_dict(paper):
    return {
        "id": paper.id,
        "title": paper.title,
        "authors": paper.authors,
        "venue": paper.venue,
        "year": paper.year,
        "citations": paper.citations,
        "source": paper.source,
        "doi": paper.doi,
        "abstract": paper.abstract,
        "fields": paper.fields,
        "openAccess": paper.open_access,
        "methodology": paper.methodology,
        "dataset": paper.dataset,
        "metrics": paper.metrics,
        "findings": paper.findings,
        "limitations": paper.limitations,
        "claims": paper.claims,
    }


def dataset_to_dict(dataset):
    return {
        "id": dataset.id,
        "name": dataset.name,
        "source": dataset.source,
        "license": dataset.license,
        "size": dataset.size,
        "rows": dataset.rows,
        "columns": dataset.columns,
        "task": dataset.task,
        "qualityScore": dataset.quality_score,
        "missingValues": dataset.missing_values,
        "temporalStructure": dataset.temporal_structure,
        "preview": dataset.preview,
    }


def experiment_to_dict(experiment):
    return {
        "id": experiment.id,
        "name": experiment.name,
        "model": experiment.model,
        "dataset": experiment.dataset,
        "rmse": experiment.rmse,
        "mae": experiment.mae,
        "r2": experiment.r2,
        "status": experiment.status,
        "executionTime": experiment.execution_time,
        "parameters": experiment.parameters,
    }


def claim_to_dict(claim):
    return {
        "id": claim.id,
        "claim": claim.claim,
        "source": claim.source,
        "span": claim.span,
        "confidence": claim.confidence,
        "status": claim.status,
        "verifier": claim.verifier,
    }


def agent_to_dict(agent):
    return {
        "id": agent.id,
        "name": agent.name,
        "role": agent.role,
        "status": agent.status,
        "progress": agent.progress,
        "currentTask": agent.current_task,
        "logs": agent.logs,
        "latencyMs": agent.latency_ms,
        "tokens": agent.tokens,
    }
