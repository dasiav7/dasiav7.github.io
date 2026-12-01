-- Fill spans marked .last-updated with the date of the latest change to the CV or publication content
local function last_change()
  local h = io.popen('git log -1 --format=%cd --date=format:"%-d %B %Y" -- _cv-main.qmd _cv-skills.qmd _pubs-content.qmd cv.qmd cv-pdf.qmd 2>/dev/null')
  local d = h and h:read("*l")
  if h then h:close() end
  if d and d ~= "" then return d end
  return os.date("%-d %B %Y")
end

function Span(el)
  if el.classes:includes("last-updated") then
    return pandoc.Str(last_change())
  end
end
