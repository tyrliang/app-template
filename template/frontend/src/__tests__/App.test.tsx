/// <reference types="vitest/globals" />

import { render, screen } from "@testing-library/react"
import { expect, test } from "vitest"
import App from "../App"
import { AuthProvider } from "@/contexts/AuthContext"
import { ErrorBoundary } from "@/components/layout/ErrorBoundary"
import { TooltipProvider } from "@/components/ui/tooltip"

test("App renders without crashing", () => {
  render(
    <ErrorBoundary>
      <AuthProvider>
        <TooltipProvider>
          <App />
        </TooltipProvider>
      </AuthProvider>
    </ErrorBoundary>
  )

  // App shows "Loading..." while checking auth and setup status
  expect(screen.getByText("Loading...")).toBeDefined()
})
