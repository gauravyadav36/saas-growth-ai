-- PostgreSQL + pgvector target schema (spec section 6).
-- Local MVP uses SQLite (src/saas_growth/memory.py) with the same concepts.
CREATE EXTENSION IF NOT EXISTS vector;
CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE companies (id UUID PRIMARY KEY DEFAULT gen_random_uuid(), name TEXT NOT NULL,
  product TEXT, icp TEXT, business_model TEXT, website TEXT, created_at TIMESTAMPTZ DEFAULT now());
CREATE TABLE users (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_id UUID REFERENCES companies(id), email TEXT UNIQUE NOT NULL, role TEXT NOT NULL DEFAULT 'member');
CREATE TABLE agents (id TEXT PRIMARY KEY, name TEXT NOT NULL, department TEXT NOT NULL, version TEXT NOT NULL);
CREATE TABLE agent_versions (agent_id TEXT REFERENCES agents(id), version TEXT, config JSONB,
  PRIMARY KEY (agent_id, version));
CREATE TABLE skills (name TEXT PRIMARY KEY, version TEXT NOT NULL DEFAULT '1.0.0');
CREATE TABLE agent_skills (agent_id TEXT REFERENCES agents(id), skill_name TEXT REFERENCES skills(name),
  PRIMARY KEY (agent_id, skill_name));
CREATE TABLE tools (name TEXT PRIMARY KEY, kind TEXT, env_var TEXT);
CREATE TABLE tool_permissions (agent_id TEXT REFERENCES agents(id), tool_name TEXT REFERENCES tools(name),
  PRIMARY KEY (agent_id, tool_name));
CREATE TABLE growth_objectives (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_id UUID REFERENCES companies(id), objective TEXT NOT NULL, status TEXT DEFAULT 'active',
  created_at TIMESTAMPTZ DEFAULT now());
CREATE TABLE growth_tasks (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_id UUID REFERENCES companies(id), objective_id UUID REFERENCES growth_objectives(id),
  agent_id TEXT, status TEXT DEFAULT 'pending', payload JSONB, created_at TIMESTAMPTZ DEFAULT now());
CREATE TABLE task_dependencies (task_id UUID REFERENCES growth_tasks(id),
  depends_on UUID REFERENCES growth_tasks(id), PRIMARY KEY (task_id, depends_on));
CREATE TABLE agent_executions (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_id UUID REFERENCES companies(id), agent_id TEXT, task_id TEXT,
  result JSONB, status TEXT, duration_ms INT, error_code TEXT, created_at TIMESTAMPTZ DEFAULT now());
CREATE TABLE research_documents (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_id UUID REFERENCES companies(id), title TEXT, body TEXT, source_url TEXT,
  embedding vector(1536), embedding_version TEXT, created_at TIMESTAMPTZ DEFAULT now());
CREATE TABLE competitor_profiles (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_id UUID REFERENCES companies(id), name TEXT, data JSONB, updated_at TIMESTAMPTZ DEFAULT now());
CREATE TABLE customer_personas (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_id UUID REFERENCES companies(id), data JSONB, created_at TIMESTAMPTZ DEFAULT now());
CREATE TABLE company_knowledge (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_id UUID REFERENCES companies(id), title TEXT, body TEXT, source TEXT,
  embedding vector(1536), created_at TIMESTAMPTZ DEFAULT now());
CREATE TABLE growth_experiments (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_id UUID REFERENCES companies(id), hypothesis TEXT, status TEXT DEFAULT 'draft',
  primary_metric TEXT, created_at TIMESTAMPTZ DEFAULT now());
CREATE TABLE experiment_results (experiment_id UUID REFERENCES growth_experiments(id),
  result JSONB, created_at TIMESTAMPTZ DEFAULT now());
CREATE TABLE content_assets (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_id UUID REFERENCES companies(id), title TEXT, body TEXT, status TEXT DEFAULT 'draft');
CREATE TABLE campaigns (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_id UUID REFERENCES companies(id), channel TEXT, name TEXT, spend NUMERIC,
  conversions INT, status TEXT DEFAULT 'draft');
CREATE TABLE leads (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_id UUID REFERENCES companies(id), name TEXT, email TEXT, company TEXT,
  score NUMERIC, source TEXT, consent BOOLEAN DEFAULT FALSE);
CREATE TABLE crm_events (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_id UUID REFERENCES companies(id), event JSONB, created_at TIMESTAMPTZ DEFAULT now());
CREATE TABLE customer_events (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_id UUID REFERENCES companies(id), event JSONB, created_at TIMESTAMPTZ DEFAULT now());
CREATE TABLE revenue_metrics (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_id UUID REFERENCES companies(id), mrr NUMERIC, kind TEXT DEFAULT 'actual',
  period DATE, created_at TIMESTAMPTZ DEFAULT now());
CREATE TABLE approval_requests (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_id UUID REFERENCES companies(id), agent_id TEXT, action TEXT, detail TEXT,
  status TEXT DEFAULT 'pending', decided_by TEXT, created_at TIMESTAMPTZ DEFAULT now());
CREATE TABLE audit_logs (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  company_id UUID REFERENCES companies(id), agent_id TEXT, action TEXT, detail TEXT,
  created_at TIMESTAMPTZ DEFAULT now());
CREATE TABLE agent_evaluations (id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  agent_id TEXT, scores JSONB, created_at TIMESTAMPTZ DEFAULT now());

-- Tenant isolation: enable RLS and add per-table policies keyed on
-- current_setting('app.company_id') before production use.
