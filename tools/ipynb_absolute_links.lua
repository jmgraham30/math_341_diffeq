-- Notebook (ipynb) output only: point relative links at the live course site, so that the Colab copies
-- of pages keep working links. Images are left alone: the notebook writer embeds them in the .ipynb.
-- The website itself keeps relative links, which Quarto checks at render time (a missing page gives
-- "Unable to resolve link target").
-- Registered under format: ipynb: filters: in _quarto.yml.
local SITE = "https://math341diffeq.netlify.app/"

local function absolute(t)
  if t == "" or t:match("^#") or t:match("^%a[%w+.-]*:") or t:match("^//") then return nil end
  local path, frag = t:match("^([^#?]*)(.*)$")
  path = path:gsub("^%./", "")
  path = path:gsub("%.qmd$", ".html")
  if path == "index.html" then path = "" end
  return SITE .. path .. frag
end

function Link(el)
  local t = absolute(el.target)
  if t then el.target = t; return el end
end

