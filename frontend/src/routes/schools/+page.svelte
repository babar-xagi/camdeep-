<script lang="ts">
	import { onMount } from 'svelte';
	import { apiGet } from '#lib/api';

	type School = {
		slug: string;
		name: string;
		description: string | null;
		city: string;
		state_province: string;
		principal_name: string;
		total_students: number;
		established_year: number | null;
	};

	let schools = $state<School[]>([]);
	let error = $state('');
	let loaded = $state(false);

	onMount(async () => {
		try {
			schools = await apiGet<School[]>('/schools');
		} catch (err) {
			error = err instanceof Error ? err.message : 'Unable to load schools.';
		} finally {
			loaded = true;
		}
	});
</script>

<section class="mx-auto max-w-6xl px-4 py-16">
	<h1 class="text-5xl">Partner schools</h1>
	<p class="mt-4 max-w-2xl text-navy/70">Schools appear here when the partnership is active and the MOU is signed.</p>
	{#if error}<p class="mt-8 text-red-700">{error}</p>{/if}
	{#if loaded && !schools.length && !error}
		<p class="mt-10 rounded-2xl bg-sand p-8">No partner schools are public yet.</p>
	{/if}
	<div class="mt-10 grid gap-5 md:grid-cols-2">
		{#each schools as school}
			<a href={`/schools/${school.slug}`} class="rounded-2xl border border-navy/10 bg-white p-6">
				<p class="text-sm font-semibold text-gold">MOU signed</p>
				<h2 class="mt-2 text-2xl">{school.name}</h2>
				<p class="text-sm text-navy/60">{school.city}, {school.state_province}</p>
				<p class="mt-3 text-navy/70">{school.description}</p>
				<p class="mt-4 text-sm">Principal: {school.principal_name}</p>
			</a>
		{/each}
	</div>
</section>
