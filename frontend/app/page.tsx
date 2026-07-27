"use client";

import { useEffect, useState } from "react";

import {
  ApiHealthResponse,
  getApiHealth,
} from "@/services/api";


type ConnectionStatus =
  | "loading"
  | "connected"
  | "error";


export default function HomePage() {
  const [status, setStatus] =
    useState<ConnectionStatus>("loading");

  const [apiData, setApiData] =
    useState<ApiHealthResponse | null>(null);

  const [errorMessage, setErrorMessage] =
    useState<string>("");


  useEffect(() => {
    async function checkBackend(): Promise<void> {
      try {
        const data = await getApiHealth();

        setApiData(data);
        setStatus("connected");

      } catch (error: unknown) {
        const message =
          error instanceof Error
            ? error.message
            : "알 수 없는 오류가 발생했습니다.";

        setErrorMessage(message);
        setStatus("error");
      }
    }

    void checkBackend();
  }, []);


  return (
    <main
      style={{
        minHeight: "100vh",
        padding: "48px",
        backgroundColor: "#f4f7fb",
        fontFamily: "Arial, sans-serif",
      }}
    >
      <section
        style={{
          maxWidth: "760px",
          margin: "0 auto",
          padding: "32px",
          backgroundColor: "#ffffff",
          borderRadius: "16px",
          boxShadow: "0 8px 30px rgba(0, 0, 0, 0.08)",
        }}
      >
        <p
          style={{
            margin: 0,
            color: "#2563eb",
            fontWeight: 700,
          }}
        >
          AI IT HELPDESK
        </p>

        <h1>
          사내 IT 문의·티켓 관리 시스템
        </h1>

        <p>
          Python·FastAPI와 TypeScript·Next.js의
          연결 상태를 확인하는 최초 화면입니다.
        </p>

        <hr
          style={{
            margin: "24px 0",
            border: 0,
            borderTop: "1px solid #e5e7eb",
          }}
        />

        {status === "loading" && (
          <p>백엔드 연결을 확인하고 있습니다.</p>
        )}

        {status === "connected" && apiData && (
          <div>
            <p
              style={{
                color: "#15803d",
                fontWeight: 700,
              }}
            >
              FastAPI 연결 성공
            </p>

            <dl>
              <dt>상태</dt>
              <dd>{apiData.status}</dd>

              <dt>애플리케이션</dt>
              <dd>{apiData.application}</dd>

              <dt>환경</dt>
              <dd>{apiData.environment}</dd>
            </dl>
          </div>
        )}

        {status === "error" && (
          <div>
            <p
              style={{
                color: "#dc2626",
                fontWeight: 700,
              }}
            >
              FastAPI 연결 실패
            </p>

            <p>{errorMessage}</p>
          </div>
        )}
      </section>
    </main>
  );
}