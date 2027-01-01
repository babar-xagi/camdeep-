<script lang="ts">
	import { onMount } from 'svelte';
	import { page } from '$app/state';
	import { apiGet } from '#lib/api';

	type Certificate = {
		certificate_id: string;
		is_verified: boolean;
		student_name: string;
		school: string;
		title: string;
		skill_level: string | null;
		final_score: number | null;
		issue_date: string;
		status: string;
	};

	let certificateId = $state(page.url.searchParams.get('id') ?? '');
	let result = $state<Certificate | null>(null);
	let error = $state('');

	async function verify(event?: Event) {
		event?.preventDefault();
		error = '';
		result = null;
		const id = certificateId.trim();
		certificateId = id;
		if (!/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(id)) {
			error = 'Enter a valid certificate ID.';
			return;
		}
		try {
			result = await apiGet<Certificate>(`/certificates/verify/${id}`);
		} catch {
			error = 'No certificate was found for that ID.';
		}
	}

	onMount(() => {
		if (certificateId) verify();
	});
</script>

<section class="page page-narrow">
	<p class="eyebrow">Certificates</p>
	<h1 class="mt-4 text-5xl">Verify a certificate</h1>
	<form class="mt-8 flex flex-col gap-3 sm:flex-row" onsubmit={verify}>
		<input class="field" placeholder="Certificate ID" bind:value={certificateId} required />
		<button class="btn btn-primary">Verify</button>
	</form>
	{#if error}<p class="mt-6 text-red-700">{error}</p>{/if}
	{#if result}
		<div class="card mt-8 p-6">
			<p class="text-sm font-semibold {result.is_verified ? 'text-green-700' : 'text-red-700'}">
				{result.is_verified ? 'Valid certificate' : 'Certificate is not active'}
			</p>
			<h2 class="mt-2 text-2xl">{result.title}</h2>
			<p class="mt-2">{result.student_name} · {result.school}</p>
			<p class="mt-2 text-sm text-navy/55">Issued {result.issue_date}</p>
		</div>
	{/if}
</section>
